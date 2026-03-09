"""Модель квадрата."""

from __future__ import annotations

from dataclasses import dataclass

from vector_editor.models.base import Figure


@dataclass(slots=True)
class Square(Figure):
    """Фигура квадрат."""

    x: float
    y: float
    side: float

    def __post_init__(self) -> None:
        """Проверка параметров квадрата."""
        if self.side <= 0:
            raise ValueError("сторона должна быть положительным числом.")

    @property
    def figure_name(self) -> str:
        """Вернуть имя фигуры."""
        return "Квадрат"

    def params_to_string(self) -> str:
        """Вернуть параметры квадрата для вывода."""
        return f"x={self.x} y={self.y} side={self.side}"
