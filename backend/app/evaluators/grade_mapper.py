"""Grade Mapper

점수를 등급으로 변환
"""

from ..models.enums import Grade, CriticalFlag


class GradeMapper:
    """등급 매퍼"""

    # 등급 경계
    GRADE_THRESHOLDS = [
        (90, Grade.A_PLUS),
        (80, Grade.A),
        (70, Grade.B_PLUS),
        (60, Grade.B),
        (50, Grade.C),
        (30, Grade.D),
        (0, Grade.F),
    ]

    # 치명적 플래그별 등급 제한
    CRITICAL_GRADE_LIMITS = {
        CriticalFlag.HONEYPOT.value: Grade.F,
        CriticalFlag.HACKED_UNRESOLVED.value: Grade.F,
        CriticalFlag.HIDDEN_MINT.value: Grade.F,
        CriticalFlag.RUGPULL_HISTORY.value: Grade.F,
        CriticalFlag.HIGH_TAX.value: Grade.D,
        CriticalFlag.NO_SOURCE.value: Grade.C,
    }

    def map_grade(
        self,
        total_score: int,
        critical_flags: list[str],
        penalty: int = 0,
    ) -> dict:
        """점수와 플래그를 기반으로 등급 결정"""
        # 패널티 적용
        adjusted_score = max(0, total_score - penalty)

        # 점수 기반 등급
        score_grade = self._score_to_grade(adjusted_score)

        # 치명적 플래그로 인한 등급 제한
        limited_grade = self._apply_critical_limits(score_grade, critical_flags)

        return {
            "grade": limited_grade.value,
            "original_score": total_score,
            "adjusted_score": adjusted_score,
            "penalty": penalty,
            "score_based_grade": score_grade.value,
            "grade_limited_by_flags": score_grade != limited_grade,
        }

    def _score_to_grade(self, score: int) -> Grade:
        """점수를 등급으로 변환"""
        for threshold, grade in self.GRADE_THRESHOLDS:
            if score >= threshold:
                return grade
        return Grade.F

    def _apply_critical_limits(
        self, score_grade: Grade, critical_flags: list[str]
    ) -> Grade:
        """치명적 플래그로 인한 등급 제한 적용"""
        grade_order = [
            Grade.A_PLUS, Grade.A, Grade.B_PLUS, Grade.B,
            Grade.C, Grade.D, Grade.F
        ]

        current_idx = grade_order.index(score_grade)

        for flag in critical_flags:
            limit_grade = self.CRITICAL_GRADE_LIMITS.get(flag)
            if limit_grade:
                limit_idx = grade_order.index(limit_grade)
                if limit_idx > current_idx:
                    current_idx = limit_idx

        return grade_order[current_idx]
