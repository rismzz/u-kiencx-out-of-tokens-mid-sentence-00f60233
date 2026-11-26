#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence.

Deterministic program: writes the funniest one-line error message
an AI agent shows when it runs out of tokens mid-sentence (140
characters or fewer) to entry.txt. Stdlib only, no network, no
randomness, no model calls — the same line every run.
"""

import os
from pathlib import Path

# The joke: the error message performs the failure it describes —
# it runs out of tokens mid-sentence and cuts off mid-word, so the
# reader experiences the bug instead of just reading about it. The
# missing "tly" is the whole joke: the message could not afford
# to finish itself.
LINE = "Error: out of tokens mid-sentence. This sentence will now end abrup"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
