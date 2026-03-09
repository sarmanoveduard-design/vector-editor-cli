"""Сервис хранения и управления фигурами."""

from __future__ import annotations

from collections.abc import Iterable

from vector_editor.models import Circle
from vector_editor.models import Figure
from vector_editor.models import Point
from vector_editor.models import Segment
from vector_editor.models import Square


class FigureManager:
    """Управление жизненным циклом фигур и их хранением в памяти."""

    def __init__(self) -> None:
        self._figures: dict[int, Figure] = {}
        self._next_id = 1

    def create_figure(self, figure_type: str, args: list[str]) -> Figure:
        """Создать фигуру из аргументов CLI."""
        creator_map = {
            "point": self._create_point,
            "segment": self._create_segment,
            "circle": self._create_circle,
            "square": self._create_square,
        }

        creator = creator_map.get(figure_type)
        if creator is None:
            message = (
                "неизвестный тип фигуры. Доступно: "
                "point, segment, circle, square."
            )
            raise ValueError(message)

        figure = creator(args)
        self._figures[figure.figure_id] = figure
        return figure

    def delete_figure(self, figure_id: int) -> bool:
        """Удалить фигуру по ID."""
        return self._figures.pop(figure_id, None) is not None

    def list_figures(self) -> list[Figure]:
        """Вернуть все фигуры, отсортированные по ID."""
        figure_ids = sorted(self._figures)
        return [
            self._figures[figure_id]
            for figure_id in figure_ids
        ]

    def _create_point(self, args: list[str]) -> Point:
        values = self._parse_floats(
            args=args,
            expected_count=2,
            usage="create point <x> <y>",
        )
        return Point(
            figure_id=self._generate_id(),
            x=values[0],
            y=values[1],
        )

    def _create_segment(self, args: list[str]) -> Segment:
        values = self._parse_floats(
            args=args,
            expected_count=4,
            usage="create segment <x1> <y1> <x2> <y2>",
        )
        return Segment(
            figure_id=self._generate_id(),
            x1=values[0],
            y1=values[1],
            x2=values[2],
            y2=values[3],
        )

    def _create_circle(self, args: list[str]) -> Circle:
        values = self._parse_floats(
            args=args,
            expected_count=3,
            usage="create circle <x> <y> <radius>",
        )
        return Circle(
            figure_id=self._generate_id(),
            x=values[0],
            y=values[1],
            radius=values[2],
        )

    def _create_square(self, args: list[str]) -> Square:
        values = self._parse_floats(
            args=args,
            expected_count=3,
            usage="create square <x> <y> <side>",
        )
        return Square(
            figure_id=self._generate_id(),
            x=values[0],
            y=values[1],
            side=values[2],
        )

    def _generate_id(self) -> int:
        """Сгенерировать следующий уникальный ID."""
        figure_id = self._next_id
        self._next_id += 1
        return figure_id

    @staticmethod
    def _parse_floats(
        args: Iterable[str],
        expected_count: int,
        usage: str,
    ) -> list[float]:
        """Преобразовать строковые аргументы в список float."""
        values = list(args)

        if len(values) != expected_count:
            raise ValueError(
                f"неверные параметры. Использование: {usage}"
            )

        try:
            return [float(value) for value in values]
        except ValueError as exc:
            raise ValueError(
                "все числовые параметры должны быть корректными числами."
            ) from exc
