"""make.fun entry: One Line for 2027: Bitcoin and AI.

Writes one honest, checkable prediction (<= 200 characters) to
/output/entry.txt, per the bounty rules.
"""

from pathlib import Path

LINE = (
    "By the end of 2027, Bitcoin will be the boring part — "
    "the wild part is your AI agent negotiating its own salary in sats."
)


def output_path() -> Path:
    # The grader reads /output/entry.txt; when that root is not writable
    # (local runs), fall back to an output/ dir beside this file. Paths are
    # resolved from this file's location, never the working directory.
    root = Path("/output")
    if root.is_dir() or root.parent.is_dir() and _writable(root.parent):
        return root / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def _writable(path: Path) -> bool:
    import os

    return os.access(path, os.W_OK)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must fit the 200-character gate"
    out = output_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    # The call is deliberately falsifiable by 31 Dec 2027: either agents
    # are visibly bargaining over their own pay in sats, or they are not,
    # while Bitcoin itself has faded into background infrastructure.
    out.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)}-character entry to {out}")


if __name__ == "__main__":
    main()
