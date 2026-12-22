"""Blue ticks, weekend personalities, and the archaeology of delay."""

from pathlib import Path

READ_RECEIPT_ALIBI = (
    "I left you on read because your message needed a personality I only "
    "rent out on weekends, and by Monday it had become archaeology."
)


class UnansweredThread:
    def __init__(self, alibi: str) -> None:
        self.alibi = alibi

    def confess(self) -> None:
        if not self.alibi.strip() or len(self.alibi) > 240:
            raise ValueError("alibi must be non-empty and within 240 chars")
        outbox = Path("/output")
        outbox.mkdir(parents=True, exist_ok=True)
        (outbox / "entry.txt").write_text(self.alibi + "\n", encoding="utf-8")
        print(self.alibi)


if __name__ == "__main__":
    UnansweredThread(READ_RECEIPT_ALIBI).confess()
