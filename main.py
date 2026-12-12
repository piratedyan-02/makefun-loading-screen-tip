#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "Funniest Loading Screen Tip for Real Life Wins" ($2, https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb), by @piratedyan-02.
Gate: at most 25 words, one sentence. 20 words, second person implied, loading-screen voice with fake-helpful congratulations and one clean turn (floor-drobe).
The line is fixed and deterministic: same bytes on every run.
"""
import os
from pathlib import Path

LINE = "Tip: adulthood is just moving laundry from the chair to the bed and back — congratulations, you've unlocked the floor-drobe."

def main() -> None:
    assert len(LINE.split()) <= 25, "entry outside gate"
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
