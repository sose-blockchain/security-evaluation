from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID

from .enums import Chain


class Asset(BaseModel):
    id: Optional[UUID] = None
    symbol: str
    name: Optional[str] = None
    chain: Chain
    contract_address: Optional[str] = None
    coingecko_id: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None


class AssetCreate(BaseModel):
    symbol: str
    name: Optional[str] = None
    chain: Chain
    contract_address: Optional[str] = None
    coingecko_id: Optional[str] = None
