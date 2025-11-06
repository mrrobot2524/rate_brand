import pytest
from analyzer.file_reader import FileReader


def test_read_single_file(temp_csv_file, sample_products):
    file_path = temp_csv_file(sample_products)
    result = FileReader.read_files([file_path])

    assert len(result) == 4
    assert result[0]['brand'] == 'apple'
    assert result[1]['rating'] == '4.8'


def test_read_multiple_files(temp_csv_file, sample_products):
    file1 = temp_csv_file(sample_products[:2], 'file1.csv')
    file2 = temp_csv_file(sample_products[2:], 'file2.csv')

    result = FileReader.read_files([file1, file2])

    assert len(result) == 4
    assert result[0]['brand'] == 'apple'
    assert result[3]['brand'] == 'apple'


def test_file_not_found():
    with pytest.raises(FileNotFoundError):
        FileReader.read_files(['nonexistent.csv'])


def test_missing_required_fields(temp_csv_file):
    invalid_data = [
        {'name': 'product1', 'brand': 'brand1'}  
    ]
    file_path = temp_csv_file(invalid_data)

    with pytest.raises(ValueError, match="Missing required fields"):
        FileReader.read_files([file_path])


def test_empty_file(tmp_path):
    empty_file = tmp_path / 'empty.csv'
    empty_file.write_text('')

    with pytest.raises(ValueError, match="Empty CSV file"):
        FileReader.read_files([str(empty_file)])
