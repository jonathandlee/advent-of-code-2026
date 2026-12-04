from pathlib import Path
from typing import List, Optional, Union


def load_input(path: Optional[Union[str, Path]] = None) -> List[List[str]]:
    """Load whitespace-separated strings, preserving each line as a row."""
    input_path = Path(path) if path is not None else Path(__file__).with_name("input.txt")

    rows: List[List[str]] = []
    with input_path.open(encoding="utf-8") as input_file:
        for line in input_file:
            values = line.split()
            if values:
                rows.append(values)
    return rows
