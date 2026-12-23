"""Write the one-line excuse to the output folder."""

import os
from pathlib import Path

# Final wording: the negotiation ends on the payment.
EXCUSE = (
    "Sorry I'm late — my cat sat on both shoes and held out through "
    "11 bribes, a treaty, and one slow blink before accepting tuna."
)


def main() -> None:
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
