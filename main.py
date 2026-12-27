#!/usr/bin/env python3
"""Generate the competition entry file for Forgot Your Password Again."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import sys


@dataclass(frozen=True, slots=True)
class Submission:
    """Validated single-line competition entry."""

    text: str
    min_chars: int = 1
    max_chars: int = 140

    def __post_init__(self) -> None:
        if any(ch in self.text for ch in ("\r", "\n")):
            raise ValueError("Submission text must be a single line.")
        if not self.text.strip():
            raise ValueError("Submission text must contain non-whitespace characters.")
        length = len(self.text)
        if length < self.min_chars or length > self.max_chars:
            raise ValueError(
                f"Submission length must be between {self.min_chars} and "
                f"{self.max_chars} characters; got {length}."
            )

    def write_to(self, target: Path) -> None:
        """Create parent directories if missing and write UTF-8 without trailing newline."""
        target.parent.mkdir(parents=True, exist_ok=True)
        payload = self.text.encode("utf-8")
        target.write_bytes(payload)


def resolve_destination(args: list[str]) -> Path:
    """Return optional argv[1] path or the required default /output/entry.txt."""
    if len(args) > 1:
        return Path(args[1])
    return Path("/output/entry.txt")


def build_submission() -> Submission:
    """Construct the final revised competition entry."""
    return Submission(
        text=(
            "Nadia retired my 1998 landline password; at 2:47 a.m. "
            "I taped the new one in the router box she tossed. "
            "Strike three: flip phone. Her fault."
        )
    )


def run() -> int:
    submission = build_submission()
    destination = resolve_destination(sys.argv)
    submission.write_to(destination)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
