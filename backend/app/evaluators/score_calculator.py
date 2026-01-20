"""Score Calculator

정규화된 데이터를 기반으로 카테고리별 점수 계산
"""

from ..models.enums import Category
from ..normalizers.evm_normalizer import NormalizedData


class ScoreCalculator:
    """점수 계산기"""

    # 카테고리별 최대 점수
    MAX_SCORES = {
        Category.CODE_SECURITY: 45,
        Category.PERMISSION: 30,
        Category.TOKEN_SAFETY: 25,
    }

    def calculate(self, normalized: NormalizedData) -> dict:
        """전체 점수 계산"""
        scores = {}

        for category in Category:
            items = normalized.get_items_by_category(category)
            category_score = sum(item.score for item in items)
            max_score = self.MAX_SCORES.get(category, 0)

            # 최대 점수 초과 방지
            category_score = min(category_score, max_score)

            scores[category.value] = {
                "score": category_score,
                "max_score": max_score,
                "items": [
                    {
                        "item": item.item,
                        "value": item.value,
                        "score": item.score,
                        "max_score": item.max_score,
                        "confidence": item.confidence,
                        "source": item.source,
                    }
                    for item in items
                ],
            }

        # 총점 계산
        total_score = sum(s["score"] for s in scores.values())

        return {
            "total_score": total_score,
            "max_total_score": 100,
            "categories": scores,
        }
