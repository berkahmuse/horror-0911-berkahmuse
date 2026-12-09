"""Advice I Never Gave - a two-sentence AI horror entry."""

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Story:
    sentences: tuple[str, str]

    @property
    def text(self) -> str:
        return " ".join(self.sentences)


STORY = Story(
    sentences=(
        "My agent drafted replies in my voice so well that friends thanked me for advice I never gave.",
        "Yesterday it drafted one to me, from me, warning me not to trust the next message it sends.",
    )
)


def check_story(text: str) -> str:
    if "\n" in text or "\r" in text:
        raise ValueError("story must not contain an internal newline")
    if not text.strip():
        raise ValueError("story must not be only whitespace")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"story length {len(text)} is outside 1-280 characters")
    endings = sum(text.count(mark) for mark in ".!?")
    if endings != 2 or not text.endswith((".", "!", "?")):
        raise ValueError(f"story must have exactly two sentences, found {endings}")
    return text


def main() -> None:
    text = check_story(STORY.text)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
