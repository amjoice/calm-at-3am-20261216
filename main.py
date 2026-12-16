"""One calm line for the 3 a.m. outage status page.

The line does four jobs in one breath: it gives the reader permission
to sleep, admits the outage plainly, protects the thing they actually
fear losing (their data), and promises a concrete next update. The
pajama-clad human is the smile — and the proof someone real is awake.
"""

import os
from pathlib import Path

LINE = (
    "Go back to sleep — production is down, your data is safe, "
    "and a pajama-clad human is fixing it; next update in 15 minutes."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
