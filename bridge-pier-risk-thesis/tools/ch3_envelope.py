"""Precompute the Chapter 3 damage envelope of the representative 1.3 m square pier.

Writes ch03_damage/data/envelope.json, which the Chapter 3 scenes read (so a render doesn't
redo the fibre-section sweep). Run from the series folder:  python tools/ch3_envelope.py
Takes about 25 minutes.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.damage import FibreSection, damage_envelope  # noqa: E402

sec = FibreSection()
# P / (fck Ag) with COMPRESSION POSITIVE here (the thesis writes compression as negative).
# The square pier holds about 1.45 fck Ag in compression and 0.65 fck Ag in tension, so this
# spans most of the range between Ptp and Pcp, which Step 3 of Section 3.3.1 asks for.
p_ratios = [-0.55, -0.40, -0.25, -0.10, 0.0, 0.102, 0.25, 0.40, 0.55, 0.70, 0.85, 1.0, 1.2]
env = damage_envelope(sec, H=10_000.0, p_ratios=p_ratios, angles_deg=list(range(0, 91, 5)))
out = {"sign": "keys are P/(fck Ag) with compression positive; the thesis writes compression as negative",
       "section": "1300 x 1300 mm, 124 bars of 25 mm, fck 35 MPa, fy 500 MPa, H = 10 m",
       "strains": sec.strains.__dict__,
       "envelope": {str(k): v for k, v in env.items()}}
dst = Path(__file__).resolve().parents[1] / "ch03_damage" / "data" / "envelope.json"
dst.write_text(json.dumps(out, indent=1))
print("wrote", dst)
