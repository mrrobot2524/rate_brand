# Brand Rating Analyzer

Скрипт для анализа рейтингов товаров по брендам из CSV файлов.

## Установка

python -m venv venv
source venv/bin/activate # Linux/Mac
venv\Scripts\activate # Windows
pip install -e ".[dev]"


## Использование

python -m analyzer.main --files <путь_к_csv> --report <тип_отчёта>


## Тестирование

pytest --cov=analyzer --cov-report=term-missing


## Зависимости

- `tabulate` - вывод таблиц
- `pytest`, `pytest-cov` - тестирование (dev)

Используется только стандартная библиотека: `argparse`, `csv`, `pathlib`
