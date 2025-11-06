from .base import BaseReport
from .average_rating import AverageRatingReport

REPORT_REGISTRY = {
    'average-rating': AverageRatingReport,
}


def get_report(report_name: str) -> BaseReport:
    report_class = REPORT_REGISTRY.get(report_name)
    if report_class is None:
        available = ', '.join(REPORT_REGISTRY.keys())
        raise ValueError(
            f"Unknown report: {report_name}. Available reports: {available}"
        )
    return report_class()
