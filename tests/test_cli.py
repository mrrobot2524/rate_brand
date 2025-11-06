import pytest
from analyzer.cli import parse_args, main
from analyzer.reports import REPORT_REGISTRY


def test_parse_args_success():
    args = parse_args(['--files', 'file1.csv', 'file2.csv', '--report', 'average-rating'])

    assert args.files == ['file1.csv', 'file2.csv']
    assert args.report == 'average-rating'


def test_parse_args_missing_files():
    with pytest.raises(SystemExit):
        parse_args(['--report', 'average-rating'])


def test_parse_args_missing_report():
    with pytest.raises(SystemExit):
        parse_args(['--files', 'file1.csv'])


def test_main_success(temp_csv_file, sample_products, capsys):
    file_path = temp_csv_file(sample_products)
    exit_code = main(['--files', file_path, '--report', 'average-rating'])

    assert exit_code == 0

    captured = capsys.readouterr()
    assert 'apple' in captured.out
    assert 'samsung' in captured.out
    assert '4.8' in captured.out


def test_main_file_not_found(capsys):
    exit_code = main(['--files', 'nonexistent.csv', '--report', 'average-rating'])

    assert exit_code == 1

    captured = capsys.readouterr()
    assert 'Error' in captured.err


def test_main_invalid_report(temp_csv_file, sample_products, capsys):
    file_path = temp_csv_file(sample_products)
    exit_code = main(['--files', file_path, '--report', 'invalid-report'])

    assert exit_code == 1

    captured = capsys.readouterr()
    assert 'Unknown report' in captured.err


def test_main_empty_data(temp_csv_file, capsys):
    file_path = temp_csv_file([
        {'name': 'p1', 'brand': 'test', 'price': '100', 'rating': 'invalid'}
    ])
    exit_code = main(['--files', file_path, '--report', 'average-rating'])

    assert exit_code == 0

    captured = capsys.readouterr()
    assert 'No data to display' in captured.out


def test_main_multiple_files(temp_csv_file, sample_products, capsys):
    file1 = temp_csv_file(sample_products[:2], 'file1.csv')
    file2 = temp_csv_file(sample_products[2:], 'file2.csv')

    exit_code = main(['--files', file1, file2, '--report', 'average-rating'])

    assert exit_code == 0

    captured = capsys.readouterr()
    assert 'apple' in captured.out
    assert 'xiaomi' in captured.out
