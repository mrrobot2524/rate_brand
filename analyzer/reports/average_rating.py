from typing import List, Dict, Any
from collections import defaultdict
from .base import BaseReport


class AverageRatingReport(BaseReport):
    def generate(self, data: List[Dict[str, str]]) -> List[Dict[str, Any]]:
        if not data:
            return []

        brand_ratings = defaultdict(list)

        for product in data:
            try:
                brand = product['brand'].strip()
                rating = float(product['rating'])
                brand_ratings[brand].append(rating)
            except (KeyError, ValueError) as e:
                # Skip invalid rows
                continue

        # Calculate averages
        results = []
        for brand, ratings in brand_ratings.items():
            avg_rating = sum(ratings) / len(ratings)
            results.append({
                'brand': brand,
                'average_rating': round(avg_rating, 2)
            })

        results.sort(key=lambda x: x['average_rating'], reverse=True)

        return results

    def get_headers(self) -> List[str]:
        return ['brand', 'average_rating']
