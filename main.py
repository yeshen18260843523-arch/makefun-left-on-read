"""Left-on-read excuse, delivered by a very confident imaginary reply."""

from pathlib import Path

SHOWER_REPLY = (
    "Sorry, I answered you perfectly in the shower, and my brain "
    "filed that imaginary reply as delivered, so the real chat "
    "got left on read."
)
MAX_CHARS = 240
REQUIRED_BEATS = ("shower", "imaginary reply", "delivered", "left on read")


def audit_excuse(text: str) -> str:
    """Check the joke keeps its one-sentence shower-reply mechanism."""
    if len(text) > MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} chars, limit is {MAX_CHARS}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("the excuse must be exactly one sentence")
    missing = [beat for beat in REQUIRED_BEATS if beat not in text]
    if missing:
        raise ValueError(f"missing comic beats: {', '.join(missing)}")
    if "sorry" not in text.lower():
        raise ValueError("an excuse should at least pretend to apologize")
    if text.index("shower") > text.index("delivered"):
        raise ValueError("the shower rehearsal must happen before delivery")
    if "perfectly" not in text:
        raise ValueError("the imaginary reply was, of course, perfect")
    return text


def deliver(text: str) -> Path:
    """Write to /output/entry.txt, falling back to ./entry.txt."""
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        fallback = Path("entry.txt")
        fallback.write_text(text + "\n", encoding="utf-8")
        return fallback


if __name__ == "__main__":
    print(deliver(audit_excuse(SHOWER_REPLY)))
