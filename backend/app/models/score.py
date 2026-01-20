from pydantic import BaseModel
from typing import Optional
from datetime import datetime, date
from uuid import UUID

from .enums import Grade, CriticalFlag, WarningFlag


class ScoreSummary(BaseModel):
    id: Optional[UUID] = None
    asset_id: UUID
    total_score: int
    grade: Grade
    code_security_score: Optional[int] = None
    permission_score: Optional[int] = None
    token_safety_score: Optional[int] = None
    critical_flags: list[CriticalFlag] = []
    warning_flags: list[WarningFlag] = []
    evaluated_at: Optional[datetime] = None


class ScoreTimeseries(BaseModel):
    id: Optional[UUID] = None
    asset_id: UUID
    period_type: str  # 'daily', 'weekly', 'monthly'
    period_start: date
    total_score: int
    grade: Grade
    code_security_score: Optional[int] = None
    permission_score: Optional[int] = None
    token_safety_score: Optional[int] = None
    critical_flags: list[CriticalFlag] = []
    warning_flags: list[WarningFlag] = []
    created_at: Optional[datetime] = None


class EvaluationResult(BaseModel):
    """평가 결과 (DB 저장 전 중간 결과)"""
    asset_symbol: str
    asset_name: Optional[str] = None
    chain: str
    contract_address: Optional[str] = None
    total_score: int
    grade: Grade
    code_security_score: int
    permission_score: int
    token_safety_score: int
    critical_flags: list[str] = []
    warning_flags: list[str] = []
    details: dict = {}  # 상세 평가 항목별 점수/근거
