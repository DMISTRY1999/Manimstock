"""
Spoken narration for the lectures (offline text-to-speech with Kokoro).

How it fits together
--------------------
`Lecture.say()` (common/lecture.py) shows each caption chunk on screen and, when a
voice is switched on, calls `speak(chunk)` here. `speak` turns the caption into
words a voice can read (`spoken()`), synthesises it with Kokoro, caches the WAV
file, and returns (wav_path, seconds). The scene adds the WAV as a sound and holds
the caption until the voice has finished, so picture, caption and voice stay in step.

Settings (environment variables, so nothing in the scene code has to change)
--------------------------------------------------------------------------
LECTURE_VOICE   Kokoro voice name, e.g. bf_lily (British female). "none" = captions only.
LECTURE_LANG    language code passed to Kokoro, e.g. en-gb
LECTURE_SPEED   speaking speed, 1.0 = normal
LECTURE_PAUSE_CLAUSE / _SENTENCE / _QUESTION / _TAIL   pauses (s) after a clause (, ; :),
                a sentence, a question, and at the end of each caption
LECTURE_VOICE_SETTINGS  optional voice_settings.json with the keys of DEFAULTS below
LECTURE_BLEND   optional voice blend, e.g. "bf_emma:0.7,bf_isabella:0.3" (overrides LECTURE_VOICE)
KOKORO_DIR      folder holding kokoro-v1.0.onnx and voices-v1.0.bin
LECTURE_TTS_CACHE  folder for cached WAV files (safe to delete; it is rebuilt)

To change the voice for a whole chapter, set these and re-render with
tools/render_chapter.py. See the series README for the exact commands.
"""
from __future__ import annotations

import hashlib
import os
import re
import wave
from pathlib import Path

# The published videos use deb's choice "Voice A" (Dec 11): Kokoro bf_lily, British English,
# normal speed, with natural pauses. These are the same settings as the bridge-pier series
# (voice_settings.json in the shared voice folder), so both series sound alike.
DEFAULTS = {"voice": "bf_lily", "lang": "en-gb", "speed": 1.0,
            "pause_clause": 0.28, "pause_sentence": 0.65, "pause_question": 0.85, "tail": 0.35}
_json = os.environ.get("LECTURE_VOICE_SETTINGS")        # optional path to a voice_settings.json
if _json and os.path.exists(_json):
    import json as _j
    DEFAULTS.update(_j.load(open(_json)))

VOICE = os.environ.get("LECTURE_VOICE", DEFAULTS["voice"])
LANG = os.environ.get("LECTURE_LANG", DEFAULTS["lang"])
SPEED = float(os.environ.get("LECTURE_SPEED", DEFAULTS["speed"]))
BLEND = os.environ.get("LECTURE_BLEND", "")
KOKORO_DIR = os.environ.get("KOKORO_DIR", "/home/claude/kokoro")
CACHE = Path(os.environ.get("LECTURE_TTS_CACHE", "/home/claude/tts_cache"))

# Natural pauses: each line is spoken piece by piece (sentences, then clauses), the model's own
# leading/trailing silence is trimmed, and these pauses (seconds) are put in between, so the voice
# does not run everything together in one breath (deb's feedback, Dec 11).
PAUSE_CLAUSE = float(os.environ.get("LECTURE_PAUSE_CLAUSE", DEFAULTS["pause_clause"]))        # , ; :
PAUSE_SENTENCE = float(os.environ.get("LECTURE_PAUSE_SENTENCE", DEFAULTS["pause_sentence"]))  # . !
PAUSE_QUESTION = float(os.environ.get("LECTURE_PAUSE_QUESTION", DEFAULTS["pause_question"]))  # ?
TAIL = float(os.environ.get("LECTURE_PAUSE_TAIL", DEFAULTS["tail"]))                          # end of line

ENABLED = VOICE.lower() != "none" or bool(BLEND)

_kokoro = None


# ----------------------------------------------------------------------------- caption -> speech text
# Abbreviations read letter by letter (otherwise a voice tries to pronounce them as words).
SPELL = ["LEPP", "NLE", "ULS", "SLS", "FLS", "LE", "DNV", "API", "ORE", "FE", "UK", "3DFE", "2DFE",
         "PISA", "OxCaisson"]
SPELL_KEEP = {"PISA": "Pisa", "OxCaisson": "Ox Caisson"}   # these are said as words

# Whole-phrase rewrites, tried first (longest first). Add to this list when a formula reads badly.
PHRASES = [
    ("u = (Fu/K)·f/(1−f)", "u equals, F u over K, times f over one minus f,"),
    ("1/(1−f)", "one over one minus f"),
    ("1/0.9", "one over nought point nine"),
    ("1/0.1", "one over nought point one"),
    ("F ≈ Ku / (Ku/Fu) = Fu", "F is about K u, divided by K u over F u, which is just F u"),
    ("Ku/Fu", "K u over F u"),
    ("Fu/K", "F u over K"),
    ("K·u", "K times u"),
    ("D = Σ nᵢ / Nᵢ", "D equals the sum of n i over N i"),
    ("E = 2G(1+ν) = 3G", "E equals 2 G times one plus nu, which is 3 G"),
    ("kN·m × rad = kJ", "kilonewton metres times radians, which is kilojoules"),
    ("£97/MWh", "97 pounds per megawatt hour"),
    ("£100/MWh", "100 pounds per megawatt hour"),
    ("> ~40 m", "deeper than about 40 metres"),
    ("< 1 s", "under one second"),
    ("36 h", "36 hours"),
    ("1.7 h vs 14 s", "1.7 hours versus 14 seconds"),
    ("+k u₂", "plus k u 2"),
    ("−k u₂", "minus k u 2"),
    ("P·S", "P dot S"),
    ("M × θ", "M times theta"),
    ("H_max", "H max"),
    ("Fig. ", "Figure "),
    ("(Ch ", "(Chapter "),
    ("Ch. ", "Chapter "),
    ("e.g.", "for example"),
    ("i.e.", "that is"),
    ("vs ", "versus "),
]

SYMBOLS = {
    "≈": " is about ", "≪": " much less than ", "≫": " much greater than ", "≤": " at most ",
    "≥": " at least ", "×": " times ", "−": " minus ", "–": " ", "—": ", ", "·": " ",
    "ν": "nu", "θ": "theta", "σ": "sigma", "τ": "tau", "φ": "phi", "γ": "gamma", "δ": "delta",
    "Δ": "delta ", "Σ": "sum of ", "π": "pi", "ε": "epsilon", "α": "alpha", "β": "beta",
    "₀": " nought", "₁": " 1", "₂": " 2", "₃": " 3", "ᵢ": " i", "ᵤ": " u", "′": " prime",
    "²": " squared", "³": " cubed", "Ø": "O", "°": " degrees", "%": " percent",
    "→": " gives ", "~": "about ",
}


def spoken(text: str) -> str:
    """Rewrite a caption (which may hold symbols and abbreviations) as words to be spoken."""
    s = re.sub(r"<[^>]+>", "", text)               # pango markup
    s = s.replace("**", "").replace("==", "")
    for a, b in sorted(PHRASES, key=lambda p: -len(p[0])):
        s = s.replace(a, b)
    for a, b in SYMBOLS.items():
        s = s.replace(a, b)
    s = re.sub(r"\s=\s", " equals ", s)
    s = re.sub(r"\s<\s", " less than ", s)
    s = re.sub(r"\s>\s", " greater than ", s)
    for w in sorted(SPELL, key=len, reverse=True):
        say = SPELL_KEEP.get(w, " ".join(w))
        s = re.sub(rf"(?<![A-Za-z]){re.escape(w)}(?![A-Za-z])", say, s)
    # words written in capitals for emphasis (OUT, DOWN, UPWARD) are read normally
    s = re.sub(r"\b([A-Z]{3,})\b", lambda m: m.group(1).lower() if len(m.group(1)) > 3 or m.group(1) in
               ("OUT", "OFF", "TWO", "ONE", "NOT", "ALL", "AND") else m.group(1), s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


# ----------------------------------------------------------------------------- synthesis
def _engine():
    global _kokoro
    if _kokoro is None:
        from kokoro_onnx import Kokoro
        _kokoro = Kokoro(f"{KOKORO_DIR}/kokoro-v1.0.onnx", f"{KOKORO_DIR}/voices-v1.0.bin")
    return _kokoro


def _voice_arg(k):
    if not BLEND:
        return VOICE
    style = None
    for part in BLEND.split(","):
        name, w = part.split(":")
        v = k.get_voice_style(name.strip()) * float(w)
        style = v if style is None else style + v
    return style


def pieces(words: str):
    """Split spoken text into (piece, pause after it) pairs at sentence and clause breaks."""
    out = []
    for sent in re.split(r"(?<=[.!?])\s+", words):
        sent = sent.strip()
        if not sent:
            continue
        end_pause = PAUSE_QUESTION if sent.endswith("?") else PAUSE_SENTENCE
        parts = [p for p in re.split(r"(?<=[,;:])\s+(?=\S)", sent) if p.strip()]
        for j, p in enumerate(parts):
            out.append((p, end_pause if j == len(parts) - 1 else PAUSE_CLAUSE))
    return out


def _trim(a, sr, thresh=0.01, keep=0.03):
    """Cut the model's own silence at both ends of a piece (keeping a few ms)."""
    import numpy as np
    idx = np.where(np.abs(a) > thresh)[0]
    if len(idx) == 0:
        return a
    k = int(keep * sr)
    return a[max(0, idx[0] - k): min(len(a), idx[-1] + k)]


def speak(text: str):
    """Return (wav path, duration in s) for one caption chunk, synthesising it if not cached."""
    words = spoken(text)
    key = hashlib.sha1(f"{VOICE}|{BLEND}|{LANG}|{SPEED}|{PAUSE_CLAUSE}|{PAUSE_SENTENCE}|{PAUSE_QUESTION}|{TAIL}|{words}"
                       .encode()).hexdigest()[:20]
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / f"{key}.wav"
    if not path.exists():
        import numpy as np
        import soundfile as sf
        k = _engine()
        chunks, sr = [], 24000
        segs = pieces(words)
        for i, (p, pause) in enumerate(segs):
            a, sr = k.create(p, voice=_voice_arg(k), speed=SPEED, lang=LANG)
            chunks.append(_trim(a, sr))
            gap = pause if i < len(segs) - 1 else TAIL
            chunks.append(np.zeros(int(gap * sr), dtype=a.dtype))
        samples = np.concatenate(chunks) if chunks else np.zeros(sr // 4, dtype=np.float32)
        tmp = path.with_suffix(".tmp.wav")
        sf.write(str(tmp), samples, sr, subtype="PCM_16")
        tmp.replace(path)
    with wave.open(str(path)) as w:
        dur = w.getnframes() / float(w.getframerate())
    return str(path), dur
