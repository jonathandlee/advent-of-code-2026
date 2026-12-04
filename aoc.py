"""Advent of Code input parsers.

Every function takes `src`, which is either:
  - a file path (default "input.txt", relative to the notebook's folder), or
  - a raw multi-line string (anything containing a newline), handy for
    pasting the puzzle's example input.
"""
import re
from pathlib import Path
from typing import Dict, List, Tuple

_INT_RE = re.compile(r"-?\d+")


def read(src: str = "input.txt") -> str:
    """Whole input as one string, trailing newline stripped."""
    if "\n" in src:
        return src.strip("\n")
    return Path(src).read_text(encoding="utf-8").rstrip("\n")


def lines(src: str = "input.txt") -> List[str]:
    """One string per line."""
    return read(src).split("\n")


def ints(s: str) -> List[int]:
    """All integers (including negatives) found in a string.
    ints("x=-3, y=12") -> [-3, 12]
    """
    return [int(n) for n in _INT_RE.findall(s)]


def int_lines(src: str = "input.txt") -> List[int]:
    """One integer per line -> flat list."""
    return [int(line) for line in lines(src) if line.strip()]


def int_rows(src: str = "input.txt") -> List[List[int]]:
    """All integers on each line -> list of rows. Ignores any non-digit junk."""
    return [ints(line) for line in lines(src)]


def all_ints(src: str = "input.txt") -> List[int]:
    """Every integer in the whole input, flat."""
    return ints(read(src))


def words(src: str = "input.txt", sep: str = None) -> List[List[str]]:
    """Each line split on whitespace (or `sep`)."""
    return [line.split(sep) for line in lines(src)]


def grid(src: str = "input.txt") -> List[List[str]]:
    """2D character grid: g[row][col]."""
    return [list(line) for line in lines(src)]


def digit_grid(src: str = "input.txt") -> List[List[int]]:
    """2D grid of single digits: "123" -> [1, 2, 3]."""
    return [[int(ch) for ch in line] for line in lines(src)]


def grid_dict(src: str = "input.txt") -> Dict[Tuple[int, int], str]:
    """Grid as {(row, col): char}. Out-of-bounds lookups via .get() return None."""
    return {
        (r, c): ch
        for r, line in enumerate(lines(src))
        for c, ch in enumerate(line)
    }


def blocks(src: str = "input.txt") -> List[List[str]]:
    """Sections separated by blank lines -> list of blocks, each a list of lines."""
    return [block.split("\n") for block in re.split(r"\n\s*\n", read(src))]


# Neighbor offsets for grid work: (drow, dcol)
DIRS4 = [(-1, 0), (0, 1), (1, 0), (0, -1)]  # up, right, down, left
DIRS8 = DIRS4 + [(-1, -1), (-1, 1), (1, 1), (1, -1)]
