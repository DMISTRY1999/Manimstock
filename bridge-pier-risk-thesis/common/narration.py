"""Narration audio for the lecture series: one place to change the voice.

How it works
------------
1. A narration line from LectureScene.say() is split into sentences and clauses
   (split_for_breath), so the voice pauses naturally instead of running on.
2. Each chunk is spoken by the selected ENGINE and cached on disk per chunk, so
   re-rendering only synthesises what changed.
3. Optional "liven" post-processing (Praat PSOLA via parselmouth) lifts the pitch
   a little and widens its rise and fall, for a brighter, more energetic voice.
4. The chunks are joined with the pause lengths from the settings.

Settings come from voice_settings.json (the shared copy in project files, else
the copy next to this file), and can be overridden by environment variables
LECTURE_ENGINE, LECTURE_VOICE, LECTURE_SPEED.

Swapping in another voice engine
--------------------------------
Write a function ``synth(text: str, settings: dict) -> (np.ndarray, int)`` that
returns mono float samples and the sample rate, register it in ENGINES under a
name, and set "engine" to that name in voice_settings.json. Nothing in the
scenes changes; re-render and every line is spoken by the new engine. An online
engine (any cloud text-to-speech service you have an account for) fits the same
shape: call its API inside synth() and decode the audio it returns.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import wave
from pathlib import Path

import numpy as np

_HERE = Path(__file__).resolve().parent
_SHARED = Path(os.environ.get("LECTURE_VOICE_SETTINGS",
                              "/mnt/project-files/manim-theses/voice/voice_settings.json"))
DEFAULTS = {
    "engine": "kokoro",
    "voice": "bf_lily",          # a Kokoro voice name, or a blend {"bf_lily": 0.6, "af_bella": 0.4}
    "lang": "en-gb",
    "speed": 1.12,               # speaking rate inside a sentence (1.0 = model default)
    "pitch_semitones": 1.5,      # lift the whole voice a little (0 = off)
    "pitch_spread": 1.35,        # >1 widens the melody: more rise and fall (1 = off)
    "pause_clause": 0.28,        # silence after , ; :
    "pause_sentence": 0.65,      # silence after . !
    "pause_question": 0.85,      # silence after ?
    "tail": 0.35,                # silence at the end of each narration line
}


def load_settings() -> dict:
    s = dict(DEFAULTS)
    for f in (_HERE / "voice_settings.json", _SHARED):
        if f.exists():
            try:
                s.update(json.loads(f.read_text()))
            except Exception:
                pass
    if "LECTURE_ENGINE" in os.environ:
        s["engine"] = os.environ["LECTURE_ENGINE"]
    if "LECTURE_VOICE" in os.environ:
        s["voice"] = os.environ["LECTURE_VOICE"]
    if "LECTURE_SPEED" in os.environ:
        s["speed"] = float(os.environ["LECTURE_SPEED"])
    return s


SETTINGS = load_settings()
CACHE = Path(os.environ.get("LECTURE_TTS_CACHE", "/home/claude/tts_cache"))
CACHE.mkdir(parents=True, exist_ok=True)


# ----------------------------------------------------------------- splitting
def split_for_breath(text: str, s: dict = SETTINGS) -> list[tuple[str, float]]:
    """Split narration into (chunk, pause after it) pairs.

    Sentences end at . ! ? and clauses at , ; : (only when followed by a space, so
    numbers like 7,928 stay whole). Clauses under 4 words are merged with the
    next one, because a two-word chunk sounds choppy.
    """
    out: list[tuple[str, float]] = []
    for sent in [x for x in re.split(r"(?<=[.!?])\s+", text.strip()) if x]:
        end = s["pause_question"] if sent.rstrip().endswith("?") else s["pause_sentence"]
        merged, buf = [], ""
        for p in [x for x in re.split(r"(?<=[,;:])\s+", sent) if x]:
            buf = f"{buf} {p}".strip()
            if len(buf.split()) >= 4:
                merged.append(buf)
                buf = ""
        if buf:
            if merged and len(buf.split()) < 3:
                merged[-1] = f"{merged[-1]} {buf}"
            else:
                merged.append(buf)
        for i, m in enumerate(merged):
            out.append((m, end if i == len(merged) - 1 else s["pause_clause"]))
    return out


def trim(x: np.ndarray, sr: int, thr: float = 0.01) -> np.ndarray:
    """Cut the engine's own leading/trailing silence so our pauses are exact."""
    idx = np.where(np.abs(x) > thr)[0]
    if len(idx) == 0:
        return x
    return x[max(0, idx[0] - int(0.02 * sr)): min(len(x), idx[-1] + int(0.06 * sr))]


# ------------------------------------------------------------------- engines
_kokoro = None


def _kokoro_synth(text: str, s: dict):
    global _kokoro
    if _kokoro is None:
        from kokoro_onnx import Kokoro
        kd = os.environ.get("KOKORO_DIR", "/opt/kokoro")
        _kokoro = Kokoro(f"{kd}/kokoro-v1.0.onnx", f"{kd}/voices-v1.0.bin")
    v = s["voice"]
    if isinstance(v, dict):   # a weighted blend of voices
        v = sum(w * _kokoro.get_voice_style(name) for name, w in v.items())
    samples, sr = _kokoro.create(text, voice=v, speed=float(s["speed"]), lang=s["lang"])
    return samples.astype(np.float64), sr


ENGINES = {"kokoro": _kokoro_synth}


# ------------------------------------------------------------- post-process
def liven(x: np.ndarray, sr: int, semis: float, spread: float) -> np.ndarray:
    """Raise the pitch by `semis` semitones and scale its variation by `spread`."""
    if not semis and spread == 1:
        return x
    import parselmouth
    from parselmouth.praat import call
    snd = parselmouth.Sound(x, sampling_frequency=sr)
    man = call(snd, "To Manipulation", 0.01, 120, 500)
    pt = call(man, "Extract pitch tier")
    n = call(pt, "Get number of points")
    if n == 0:
        return x
    lm = np.log(call(pt, "Get mean (curve)", 0, 0))
    shift = semis * np.log(2) / 12
    for i in range(1, n + 1):
        t = call(pt, "Get time from index", i)
        f = call(pt, "Get value at index", i)
        call(pt, "Remove point", i)
        call(pt, "Add point", t, float(np.exp(lm + shift + spread * (np.log(f) - lm))))
    call([pt, man], "Replace pitch tier")
    return call(man, "Get resynthesis (overlap-add)").values[0]


# ------------------------------------------------------------------ public
def _chunk_audio(chunk: str, s: dict):
    tag = json.dumps({k: s[k] for k in ("engine", "voice", "lang", "speed", "pitch_semitones", "pitch_spread")}, sort_keys=True)
    key = hashlib.sha1(f"{tag}|{chunk}".encode()).hexdigest()[:16]
    p = CACHE / "chunks" / f"{key}.npy"
    if p.exists():
        d = np.load(p, allow_pickle=False)
        return d[1:], int(d[0])
    x, sr = ENGINES[s["engine"]](chunk, s)
    x = liven(trim(x, sr), sr, float(s["pitch_semitones"]), float(s["pitch_spread"]))
    p.parent.mkdir(parents=True, exist_ok=True)
    np.save(p, np.concatenate([[sr], x]))
    return x, sr


def speak(text: str, s: dict = SETTINGS) -> tuple[str, float]:
    """Return (wav path, duration in seconds) for one narration line."""
    import soundfile as sf
    tag = json.dumps(s, sort_keys=True)
    key = hashlib.sha1(f"{tag}|{text}".encode()).hexdigest()[:16]
    path = CACHE / f"{key}.wav"
    if not path.exists():
        chunks = split_for_breath(text, s)
        pieces, sr = [], 24000
        for i, (c, pause) in enumerate(chunks):
            x, sr = _chunk_audio(c, s)
            pieces += [x, np.zeros(int((pause if i < len(chunks) - 1 else s["tail"]) * sr))]
        y = np.concatenate(pieces)
        peak = np.abs(y).max()
        if peak > 0.98:
            y = y / peak * 0.95
        sf.write(str(path), y.astype(np.float32), sr)
    with sf.SoundFile(str(path)) as w:
        dur = len(w) / w.samplerate
    return str(path), dur


def estimate(text: str, s: dict = SETTINGS) -> float:
    """Rough spoken length for silent previews, pauses included."""
    pauses = sum(p for _, p in split_for_breath(text, s)) + s["tail"]
    return max(1.5, len(text.split()) / 2.7 * (1.05 / float(s["speed"])) + pauses)
