"""Etherscan API Collector

컨트랙트 정보 수집:
- 소스코드 검증 여부
- 컨트랙트 이름
- 컴파일러 버전
- 프록시 여부
"""

import httpx
from typing import Optional

from ..core.config import get_settings
from ..models.enums import Chain, CHAIN_IDS


# Chain별 Etherscan API 엔드포인트
ETHERSCAN_ENDPOINTS = {
    Chain.ETHEREUM: "https://api.etherscan.io/api",
    Chain.BSC: "https://api.bscscan.com/api",
    Chain.POLYGON: "https://api.polygonscan.com/api",
    Chain.ARBITRUM: "https://api.arbiscan.io/api",
    Chain.OPTIMISM: "https://api-optimistic.etherscan.io/api",
    Chain.AVALANCHE: "https://api.snowtrace.io/api",
    Chain.BASE: "https://api.basescan.org/api",
}


class EtherscanCollector:
    def __init__(self):
        self.settings = get_settings()
        self.client = httpx.AsyncClient(timeout=30.0)

    def _get_endpoint(self, chain: Chain) -> Optional[str]:
        return ETHERSCAN_ENDPOINTS.get(chain)

    async def get_contract_source(
        self, chain: Chain, contract_address: str
    ) -> Optional[dict]:
        """컨트랙트 소스코드 정보 조회"""
        endpoint = self._get_endpoint(chain)
        if not endpoint:
            return None

        params = {
            "module": "contract",
            "action": "getsourcecode",
            "address": contract_address,
            "apikey": self.settings.etherscan_api_key,
        }

        try:
            response = await self.client.get(endpoint, params=params)
            response.raise_for_status()
            data = response.json()

            if data.get("status") != "1":
                return None

            result = data.get("result", [])
            if result and len(result) > 0:
                return result[0]
            return None

        except httpx.HTTPError as e:
            print(f"Etherscan API error: {e}")
            return None

    async def get_contract_abi(
        self, chain: Chain, contract_address: str
    ) -> Optional[str]:
        """컨트랙트 ABI 조회"""
        endpoint = self._get_endpoint(chain)
        if not endpoint:
            return None

        params = {
            "module": "contract",
            "action": "getabi",
            "address": contract_address,
            "apikey": self.settings.etherscan_api_key,
        }

        try:
            response = await self.client.get(endpoint, params=params)
            response.raise_for_status()
            data = response.json()

            if data.get("status") != "1":
                return None

            return data.get("result")

        except httpx.HTTPError as e:
            print(f"Etherscan API error: {e}")
            return None

    async def close(self):
        await self.client.aclose()


def parse_etherscan_response(data: dict) -> dict:
    """Etherscan 응답을 정규화된 형식으로 변환"""
    if not data:
        return {}

    source_code = data.get("SourceCode", "")
    is_verified = bool(source_code and source_code.strip())

    return {
        # 검증 상태
        "is_verified": is_verified,
        "contract_name": data.get("ContractName") or None,
        "compiler_version": data.get("CompilerVersion") or None,
        "optimization_used": data.get("OptimizationUsed") == "1",
        "runs": data.get("Runs") or None,
        "license_type": data.get("LicenseType") or None,

        # 프록시 정보
        "is_proxy": bool(data.get("Proxy") == "1"),
        "implementation_address": data.get("Implementation") or None,

        # 소스코드 (있으면)
        "has_source_code": is_verified,
        "source_code_length": len(source_code) if source_code else 0,

        # ABI
        "abi": data.get("ABI") if data.get("ABI") != "Contract source code not verified" else None,
    }
