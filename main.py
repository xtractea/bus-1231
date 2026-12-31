#!/usr/bin/env python3
"""Write one bus-voice excuse sentence to entry.txt."""

import os

SENTENCE = (
    "I saw you waving in my left mirror, but Auntie Chen had just yanked "
    "the bell twice, I was four minutes behind schedule, and my brakes "
    "were keeping the engine warm by pretending your stop was a suggestion."
)


def main() -> int:
    sentence = SENTENCE.strip()
    assert sentence, "sentence must not be blank"
    assert 1 <= len(sentence) <= 280, "sentence must be 1-280 characters"
    assert sentence[-1] in ".!?", "sentence must end with terminal punctuation"
    assert sum(sentence.count(mark) for mark in ".!?") == 1, (
        "sentence must be a single sentence"
    )

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(sentence + "\n")
    except OSError:
        pass

    print(sentence)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
