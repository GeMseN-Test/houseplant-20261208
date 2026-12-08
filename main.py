"""Houseplant review entry: writes one line to the output folder."""

import os

# A prayer plant folds its leaves at dusk. Here that nightly habit
# becomes a verdict on the human who keeps the humidifier running.
REVIEW = (
    "She runs a humidifier all night to save me, never noticing "
    "I fold my leaves at seven just to stop watching her eat "
    "cereal standing over the sink."
)


def main() -> None:
    # The gate allows 1-199 characters; fail loudly rather than
    # shipping a line the sealed scorer would reject.
    assert 1 <= len(REVIEW) <= 199, len(REVIEW)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
