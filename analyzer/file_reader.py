import csv
from pathlib import Path
from typing import List, Dict


class FileReader:

    REQUIRED_FIELDS = {'name', 'brand', 'price', 'rating'}

    @staticmethod
    def read_files(file_paths: List[str]) -> List[Dict[str, str]]:
        all_products = []

        for file_path in file_paths:
            products = FileReader._read_single_file(file_path)
            all_products.extend(products)

        return all_products

    @staticmethod
    def _read_single_file(file_path: str) -> List[Dict[str, str]]:
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        products = []
        with open(path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)

            if reader.fieldnames is None:
                raise ValueError(f"Empty CSV file: {file_path}")

            file_fields = set(reader.fieldnames)
            missing_fields = FileReader.REQUIRED_FIELDS - file_fields
            if missing_fields:
                raise ValueError(
                    f"Missing required fields in {file_path}: {missing_fields}"
                )

            for row in reader:
                products.append(row)

        return products
