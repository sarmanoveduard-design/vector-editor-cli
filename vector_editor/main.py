"""Точка входа CLI-приложения векторного редактора."""

from vector_editor.cli.command_parser import CommandParser
from vector_editor.services.figure_manager import FigureManager


def main() -> None:
    """Запуск интерактивного CLI-режима."""
    manager = FigureManager()
    parser = CommandParser(manager)

    print("Векторный редактор CLI")
    print("Введите 'help' для списка команд.")
    print("Введите 'exit' или 'quit' для выхода.")

    while True:
        try:
            raw_command = input("> ").strip()
        except EOFError:
            print("\nВыход.")
            break
        except KeyboardInterrupt:
            print("\nВыход.")
            break

        if not raw_command:
            continue

        should_exit, output = parser.handle(raw_command)

        if output:
            print(output)

        if should_exit:
            break


if __name__ == "__main__":
    main()
