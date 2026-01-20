"""GoPlus Security API Collector

토큰 안전성 데이터 수집:
- 허니팟 여부
- 거래세 (buy/sell tax)
- 블랙리스트/화이트리스트
- 민트 가능 여부
- 일시정지 기능
"""

import httpx
from typing import Optional

from ..core.config import get_settings
from ..models.enums import Chain, CHAIN_IDS


class GoPlusCollector:
    BASE_URL = "https://api.gopluslabs.io/api/v1"

    def __init__(self):
        self.settings = get_settings()
        self.client = httpx.AsyncClient(timeout=30.0)

    async def get_token_security(
        self, chain: Chain, contract_address: str
    ) -> Optional[dict]:
        """토큰 보안 정보 조회"""
        chain_id = CHAIN_IDS.get(chain)
        if not chain_id:
            return None

        url = f"{self.BASE_URL}/token_security/{chain_id}"
        params = {"contract_addresses": contract_address.lower()}

        try:
            response = await self.client.get(url, params=params)
            response.raise_for_status()
            data = response.json()

            if data.get("code") != 1:
                return None

            result = data.get("result", {})
            token_data = result.get(contract_address.lower())
            return token_data

        except httpx.HTTPError as e:
            print(f"GoPlus API error: {e}")
            return None

    async def close(self):
        await self.client.aclose()


def parse_goplus_response(data: dict) -> dict:
    """GoPlus 응답을 정규화된 형식으로 변환"""
    if not data:
        return {}

    def to_bool(val) -> Optional[bool]:
        if val is None or val == "":
            return None
        return str(val) == "1"

    def to_float(val) -> Optional[float]:
        if val is None or val == "":
            return None
        try:
            return float(val)
        except (ValueError, TypeError):
            return None

    return {
        # 토큰 기본 정보
        "token_name": data.get("token_name"),
        "token_symbol": data.get("token_symbol"),
        "total_supply": data.get("total_supply"),
        "holder_count": data.get("holder_count"),

        # 토큰 안전성 (Token Safety)
        "is_honeypot": to_bool(data.get("is_honeypot")),
        "honeypot_with_same_creator": to_bool(data.get("honeypot_with_same_creator")),
        "buy_tax": to_float(data.get("buy_tax")),
        "sell_tax": to_float(data.get("sell_tax")),
        "slippage_modifiable": to_bool(data.get("slippage_modifiable")),
        "is_blacklisted": to_bool(data.get("is_blacklisted")),
        "is_whitelisted": to_bool(data.get("is_whitelisted")),
        "is_anti_whale": to_bool(data.get("is_anti_whale")),
        "anti_whale_modifiable": to_bool(data.get("anti_whale_modifiable")),
        "cannot_buy": to_bool(data.get("cannot_buy")),
        "cannot_sell_all": to_bool(data.get("cannot_sell_all")),
        "trading_cooldown": to_bool(data.get("trading_cooldown")),
        "transfer_pausable": to_bool(data.get("transfer_pausable")),

        # 권한 관련 (Permission)
        "is_open_source": to_bool(data.get("is_open_source")),
        "is_proxy": to_bool(data.get("is_proxy")),
        "is_mintable": to_bool(data.get("is_mintable")),
        "can_take_back_ownership": to_bool(data.get("can_take_back_ownership")),
        "owner_change_balance": to_bool(data.get("owner_change_balance")),
        "hidden_owner": to_bool(data.get("hidden_owner")),
        "selfdestruct": to_bool(data.get("selfdestruct")),
        "external_call": to_bool(data.get("external_call")),

        # 소유자 정보
        "owner_address": data.get("owner_address"),
        "creator_address": data.get("creator_address"),
        "owner_balance": data.get("owner_balance"),
        "owner_percent": to_float(data.get("owner_percent")),
        "creator_balance": data.get("creator_balance"),
        "creator_percent": to_float(data.get("creator_percent")),

        # LP 정보
        "lp_holder_count": data.get("lp_holder_count"),
        "lp_total_supply": data.get("lp_total_supply"),
        "is_true_token": to_bool(data.get("is_true_token")),
        "is_airdrop_scam": to_bool(data.get("is_airdrop_scam")),

        # DEX 정보
        "dex": data.get("dex", []),
    }
