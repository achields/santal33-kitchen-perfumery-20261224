#!/usr/bin/env python3
"""Sandalwood & Leather: a Santal 33-inspired kitchen formula (final, 2026-12-24).

Writes the recipe text to entry.txt in the output directory.
The concentrate totals exactly 10.00 g across top, heart and
base notes; it is diluted to 18% in perfumer's ethanol.
The text is 959 characters, inside the 1-1000 gate, and the
program checks length before writing and content after.
"""
import os
import sys
from pathlib import Path

FORMULA = """Sandalwood & Leather — Santal 33-inspired formula (10.00 g concentrate)
TOP: cardamom oil 0.30 g; violet leaf absolute (10% in DPG) 0.40 g; pink pepper oil 0.10 g.
HEART: iris butter (15% irones) 0.50 g; papyrus oil 0.20 g; ambrette seed CO2 0.30 g.
BASE: Australian sandalwood oil 2.20 g; amyris oil 1.00 g; Iso E Super 2.50 g; Atlas cedarwood 0.60 g; ambroxan (10% in DPG) 0.80 g; rectified birch tar (10% in DPG) 0.10 g; galaxolide musk 1.00 g.
METHOD: Weigh base into a vial first, then heart, then top; swirl clear. Rest 7 days dark, shaking daily. Dilute to 18%: 2.00 g concentrate + 9.11 g perfumer's ethanol. Macerate 14 more days; chill 2 h, paper-filter if hazy. Creamy sandalwood leads; iris/violet keep it powdery-green; birch tar whispers worn leather.
SAFETY: Patch-test a drop inside the elbow; wait 24–48 h, stop if redness/itching appears. Keep off broken skin and eyes, away from flame. Birch tar/violet leaf are potent — don't raise doses.
"""

GATE_MIN = 1
GATE_MAX = 1000


def check_gate(text: str) -> None:
    if not text.strip():
        raise SystemExit("formula is empty")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise SystemExit(f"formula is {len(text)} chars, gate is {GATE_MIN}-{GATE_MAX}")


def output_dir() -> Path:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out.mkdir(parents=True, exist_ok=True)
    return out


def main() -> int:
    check_gate(FORMULA)
    target = output_dir() / "entry.txt"
    target.write_text(FORMULA, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != FORMULA:
        raise SystemExit("written entry.txt does not match formula")
    print(f"{len(FORMULA)} chars, wrote {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
