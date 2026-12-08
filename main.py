"""Write the deterministic AgentQuest growth sentence to MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
from pathlib import Path

SENTENCE = (
    "Make each daily check-in charge one invite on your profile badge, and when "
    "an invited friend mints their first badge, both profiles unlock a matching "
    "streak badge, so daily check-ins reward members for bringing in new minters."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
