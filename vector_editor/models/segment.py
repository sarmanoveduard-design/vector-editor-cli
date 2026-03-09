"""Модель отрезка."""

from __future__ import annotations

from dataclasses import dataclass

from vector_editor.models.base import Figure


@dataclass(slots=True)
class Segment(Figure):
    """Фигура отрезок."""

    x1: float
    y1: float
    x2: float
    y2: float

    @property
    def figure_name(self) -> str:
        """Вернуть имя фигуры."""
        return "Отрезок"

    def params_to_string(self) -> str:
        """Вернуть параметры отрезка для вывода."""
        return f"({self.x1},{self.y1}) -> ({self.x2},{self.y2})"
