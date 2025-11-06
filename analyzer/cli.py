import argparse
import sys
from typing import List
from tabulate import tabulate
from .file_reader import FileReader
from .reports import get_report


def parse_args(args: List[str] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description='Analyze product ratings and generate reports'
    )

    parser.add_argument(
        '--files',
        required=True,
        nargs='+',
        help='Paths to CSV files with product data'
    )

    parser.add_argument(
        '--report',
        required=True,
        help='Name of the report to generate (e.g., average-rating)'
    )

    return parser.parse_args(args)


def main(args: List[str] = None) -> int:
    try:
        parsed_args = parse_args(args)

        # Читает данные из файла
        data = FileReader.read_files(parsed_args.files)

        # Плучает генерецию из файла
        report = get_report(parsed_args.report)

        # Генерирует
        results = report.generate(data)

        # Результат
        if not results:
            print("No data to display")
            return 0

        headers = report.get_headers()
        table_data = [[row[h] for h in headers] for row in results]

        print(tabulate(table_data, headers=headers, tablefmt='grid'))

        return 0

    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return 1
