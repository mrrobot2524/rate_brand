import pytest
from analyzer.reports.average_rating import AverageRatingReport


def test_average_rating_calculation(sample_products):
    report = AverageRatingReport()
    result = report.generate(sample_products)

    assert len(result) == 3
    assert result[0]['brand'] == 'apple'
    assert result[0]['average_rating'] == 4.8  # (4.9 + 4.7) / 2
    assert result[1]['brand'] == 'samsung'
    assert result[1]['average_rating'] == 4.8
    assert result[2]['brand'] == 'xiaomi'
    assert result[2]['average_rating'] == 4.6


def test_sorting_by_rating():
    data = [
        {'name': 'p1', 'brand': 'brand_a', 'price': '100', 'rating': '3.5'},
        {'name': 'p2', 'brand': 'brand_b', 'price': '200', 'rating': '4.8'},
        {'name': 'p3', 'brand': 'brand_c', 'price': '150', 'rating': '4.2'},
    ]

    report = AverageRatingReport()
    result = report.generate(data)

    assert result[0]['brand'] == 'brand_b'
    assert result[1]['brand'] == 'brand_c'
    assert result[2]['brand'] == 'brand_a'


def test_empty_data():
    report = AverageRatingReport()
    result = report.generate([])

    assert result == []


def test_invalid_rating_skipped():
    data = [
        {'name': 'p1', 'brand': 'apple', 'price': '100', 'rating': '4.5'},
        {'name': 'p2', 'brand': 'apple', 'price': '200', 'rating': 'invalid'},
        {'name': 'p3', 'brand': 'samsung', 'price': '150', 'rating': '4.0'},
    ]

    report = AverageRatingReport()
    result = report.generate(data)

    assert len(result) == 2
    assert result[0]['average_rating'] == 4.5 


def test_get_headers():
    report = AverageRatingReport()
    headers = report.get_headers()

    assert headers == ['brand', 'average_rating']


def test_rounding():
    data = [
        {'name': 'p1', 'brand': 'test', 'price': '100', 'rating': '4.333'},
        {'name': 'p2', 'brand': 'test', 'price': '100', 'rating': '4.666'},
    ]

    report = AverageRatingReport()
    result = report.generate(data)

    assert result[0]['average_rating'] == 4.5  # (4.333 + 4.666) / 2 = 4.4995 округлить 4.5
