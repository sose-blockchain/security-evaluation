from pydantic import BaseModel
from typing import Optional, Any
from datetime import datetime
from uuid import UUID

from .enums import Category


class RawData(BaseModel):
    id: Optional[UUID] = None
    asset_id: UUID
    source: str  # 'goplus', 'etherscan', 'github', etc.
    data_type: str
    raw_json: dict[str, Any]
    collected_at: Optional[datetime] = None


class NormalizedFinding(BaseModel):
    id: Optional[UUID] = None
    asset_id: UUID
    category: Category
    item: str  # 'honeypot', 'audit_exists', etc.
    value: Optional[str] = None
    confidence: Optional[float] = None  # 0.0 ~ 1.0
    source: Optional[str] = None
    evidence_url: Optional[str] = None
    evaluated_at: Optional[datetime] = None


class Evidence(BaseModel):
    id: Optional[UUID] = None
    finding_id: UUID
    evidence_type: str  # 'url', 'screenshot', 'api_response'
    content: Optional[str] = None
    created_at: Optional[datetime] = None
