"""
Spoken narration for the lectures (offline text-to-speech with Kokoro).

How it fits together
--------------------
`Lecture.say()` (common/lecture.py) shows each caption chunk on screen and, when the voice is on,
calls `speak(chunk)` here. `speak` first rewrites the caption as words a voice can read
(`spoken()`: symbols, formulas and abbreviations), then hands those words to `narration.speak()`,
which splits them into sentences and clauses, synthesises each piece, adds natural pauses, and
caches the WAV. The scene adds the WAV as a sound and holds the caption until the voice finishes.

The voice
---------
deb's choice (Dec 11): "Voice B", a young, lively British female voice: the Kokoro blend
0.6 bf_alice + 0.4 af_bella, at speed 1.12, lifted 1.5 semitones with a wider pitch range, with
pauses after clauses, sentences and questions. The settings live in voice_settings.json (this
folder, and the shared copy in /mnt/project-files/manim-theses/voice/, which wins). narration.py is
the same module the bridge-pier series uses, so both series sound identical.

Environment variables
---------------------
LECTURE_VOICE=none        captions only (no audio), for quick previews
LECTURE_VOICE_SETTINGS    path to another voice_settings.json
LECTURE_ENGINE / LECTURE_SPEED   override the engine or speed (see narration.py)
KOKORO_DIR                folder holding kokoro-v1.0.onnx and voices-v1.0.bin
LECTURE_TTS_CACHE         folder for cached audio (safe to delete; it is rebuilt)

To try another voice, edit voice_settings.json (or write a new engine in narration.py) and
re-render with tools/render_chapter.py.
"""
from __future__ import annotations

import os
import re

os.environ.setdefault("KOKORO_DIR", "/home/claude/kokoro")
_VOICE_ENV = os.environ.get("LECTURE_VOICE", "")
ENABLED = _VOICE_ENV.lower() != "none"
if _VOICE_ENV.lower() == "none":
    os.environ.pop("LECTURE_VOICE")          # so narration.py keeps the voice from the settings file

import narration  # noqa: E402  (common/ is on sys.path)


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
def speak(text: str):
    """Return (wav path, duration in s) for one caption chunk, synthesising it if not cached."""
    return narration.speak(spoken(text))
