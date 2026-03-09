# Vector Editor CLI

Простой векторный редактор с интерфейсом командной строки.

## Возможности

Поддерживаемые фигуры:

- Point
- Segment
- Circle
- Square

Поддерживаемые команды:

- создание фигур
- удаление фигур
- просмотр списка фигур

## Требования

- Python 3.10+

## Запуск

Из корня проекта:

```bash
python -m vector_editor.main

## Пример использования

```text
create point 1 2
create segment 0 0 5 5
create circle 1 1 3
create square 2 2 5
list
delete 2
list
exit

## Пример вывода

```text
> create point 1 2
Создано: ID: 1 | Точка | x=1.0 y=2.0

> create segment 0 0 5 5
Создано: ID: 2 | Отрезок | (0.0,0.0) -> (5.0,5.0)

> list
ID: 1 | Точка | x=1.0 y=2.0
ID: 2 | Отрезок | (0.0,0.0) -> (5.0,5.0)

## Команды

- `create point <x> <y>`
- `create segment <x1> <y1> <x2> <y2>`
- `create circle <x> <y> <radius>`
- `create square <x> <y> <side>`
- `delete <figure_id>`
- `list`
- `help`
- `exit`
