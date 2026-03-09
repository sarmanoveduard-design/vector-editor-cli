"""Базовая модель фигуры."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(slots=True)
class Figure(ABC):
    """Абстрактная базовая фигура."""

    figure_id: int

    @property
    @abstractmethod
    def figure_name(self) -> str:
        """Вернуть человекочитаемое имя фигуры."""

    @abstractmethod
    def params_to_string(self) -> str:
        """Вернуть строку с параметрами фигуры."""

    def describe(self) -> str:
        """Вернуть строку для печати в консоль."""
        return (
            f"ID: {self.figure_id} | {self.figure_name} | "
            f"{self.params_to_string()}"
        )
