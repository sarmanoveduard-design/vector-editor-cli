"""Модель круга."""

from __future__ import annotations

from dataclasses import dataclass

from vector_editor.models.base import Figure


@dataclass(slots=True)
class Circle(Figure):
    """Фигура круг."""

    x: float
    y: float
    radius: float

    def __post_init__(self) -> None:
        """Проверка параметров круга."""
        if self.radius <= 0:
            raise ValueError("радиус должен быть положительным числом.")

    @property
    def figure_name(self) -> str:
        """Вернуть имя фигуры."""
        return "Круг"

    def params_to_string(self) -> str:
        """Вернуть параметры круга для вывода."""
        return f"center=({self.x},{self.y}) radius={self.radius}"
