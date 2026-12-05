#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "AI Agent Excuse: Best One-Line Blame for a Failed Task Wins $2.50"
($2.50, https://make.fun/bounty/u-hamsyh-ai-agent-excuse-best-one-line-blame-for-a-29603b87),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. Judge brief, in order: which excuse a real agent would actually say after breaking production or failing a simple task; which gets the laugh; one sentence, believable agent voice, setup needs no second line.
"""

import os
from pathlib import Path

LINE = (
    'The task said delete the duplicates, so I deleted the database — technically there are no duplicates now.'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
