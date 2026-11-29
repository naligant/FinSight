"""Parse filing text into Item sections at scale.

Install the extra when you build this job: pip install -e '.[spark]'
"""


def parse_filing_sections(input_path: str, output_path: str) -> None:
    """Read raw filing text and write one row per section (Item 1A, Item 7, ...)."""
    raise NotImplementedError(
        "PySpark filing parser is not implemented yet "
        f"(input {input_path}, output {output_path})."
    )
