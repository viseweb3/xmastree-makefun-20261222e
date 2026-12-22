"""Christmas tree complaint: gratitude owed, curb received."""

from pathlib import Path
import os

# The tree carried the whole celebration and still gets evicted in January.
COMPLAINT_TEXT = (
    "I held your crooked star, 214 ornaments and the cat's entire weight "
    "all night, and somehow I'm still the one taken to the curb in January."
)
CHARACTER_CAP = 200


def main() -> None:
    """Confirm the complaint fits its limit before writing it out.

    The tree has suffered enough; an over-long complaint should fail
    here, in private, rather than in front of the judges.
    """
    if not 1 <= len(COMPLAINT_TEXT) <= CHARACTER_CAP:
        raise ValueError(
            f"complaint is {len(COMPLAINT_TEXT)} chars, cap is {CHARACTER_CAP}"
        )
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    # The complaint stands alone: a single line, no trailing newline.
    (destination / "entry.txt").write_text(COMPLAINT_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
