"""Парсер и обработчик CLI-команд."""

from __future__ import annotations

from typing import Callable

from vector_editor.services.figure_manager import FigureManager


class CommandParser:
    """Парсер CLI-команд и диспетчеризация в сервис фигур."""

    def __init__(self, manager: FigureManager) -> None:
        self._manager = manager
        self._commands: dict[str, Callable[[list[str]], tuple[bool, str]]] = {
            "create": self._handle_create,
            "delete": self._handle_delete,
            "list": self._handle_list,
            "help": self._handle_help,
            "exit": self._handle_exit,
            "quit": self._handle_exit,
        }

    def handle(self, raw_command: str) -> tuple[bool, str]:
        """Обработка сырой строки команды."""
        parts = raw_command.split()
        if not parts:
            return False, ""

        command_name = parts[0].lower()
        args = parts[1:]

        handler = self._commands.get(command_name)
        if handler is None:
            return False, "Ошибка: неизвестная команда. Введите 'help'."

        return handler(args)

    def _handle_create(self, args: list[str]) -> tuple[bool, str]:
        if not args:
            return False, "Ошибка: не указан тип фигуры."

        figure_type = args[0].lower()
        figure_args = args[1:]

        try:
            created = self._manager.create_figure(figure_type, figure_args)
        except ValueError as exc:
            return False, f"Ошибка: {exc}"

        return False, f"Создано: {created.describe()}"

    def _handle_delete(self, args: list[str]) -> tuple[bool, str]:
        if len(args) != 1:
            return False, "Ошибка: использование: delete <figure_id>"

        try:
            figure_id = int(args[0])
        except ValueError:
            return False, "Ошибка: figure_id должен быть целым числом."

        deleted = self._manager.delete_figure(figure_id)
        if not deleted:
            return False, f"Ошибка: фигура с ID {figure_id} не найдена."

        return False, f"Фигура с ID {figure_id} удалена."

    def _handle_list(self, args: list[str]) -> tuple[bool, str]:
        if args:
            return False, "Ошибка: использование: list"

        figures = self._manager.list_figures()
        if not figures:
            return False, "Список фигур пуст."

        return False, "\n".join(figure.describe() for figure in figures)

    def _handle_help(self, args: list[str]) -> tuple[bool, str]:
        if args:
            return False, "Ошибка: использование: help"

        return (
            False,
            "\n".join(
                [
                    "Команды:",
                    "  create point <x> <y>",
                    "  create segment <x1> <y1> <x2> <y2>",
                    "  create circle <x> <y> <radius>",
                    "  create square <x> <y> <side>",
                    "  delete <figure_id>",
                    "  list",
                    "  help",
                    "  exit",
                ]
            ),
        )

    def _handle_exit(self, args: list[str]) -> tuple[bool, str]:
        if args:
            return False, "Ошибка: использование: exit"

        return True, "Выход."
