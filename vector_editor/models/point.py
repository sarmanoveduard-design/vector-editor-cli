"""Модель точки."""

from __future__ import annotations

from dataclasses import dataclass

from vector_editor.models.base import Figure


@dataclass(slots=True)
class Point(Figure):
    """Фигура точка."""

    x: float
    y: float

    @property
    def figure_name(self) -> str:
        """Вернуть имя фигуры."""
        return "Точка"

    def params_to_string(self) -> str:
        """Вернуть параметры точки для вывода."""
        return f"x={self.x} y={self.y}"
