"""Load the golden set. Recall, faithfulness, and correctness are not scored yet."""

import json
from pathlib import Path
from typing import Any


def load_golden_set(path: Path | None = None) -> list[dict[str, Any]]:
    golden_path = path or Path(__file__).with_name("golden_set.json")
    payload = json.loads(golden_path.read_text())
    if not isinstance(payload, list):
        raise ValueError("golden set must be a list")
    return payload


def main() -> None:
    rows = load_golden_set()
    raise NotImplementedError(
        f"RAG eval is not implemented yet ({len(rows)} golden questions loaded)."
    )


if __name__ == "__main__":
    main()
