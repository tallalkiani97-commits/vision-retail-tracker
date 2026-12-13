"""Simple line-crossing analytics for tracked boxes."""
from __future__ import annotations

def crossed_horizontal(previous_y: float | None, current_y: float, line_y: float) -> bool:
    return previous_y is not None and ((previous_y < line_y <= current_y) or (previous_y > line_y >= current_y))
