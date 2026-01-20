"""EVM Chain Normalizer

GoPlus, Etherscan 데이터를 통합하여 정규화된 평가 항목으로 변환
"""

from typing import Optional
from dataclasses import dataclass, field

from ..collectors.goplus import parse_goplus_response
from ..collectors.etherscan import parse_etherscan_response
from ..models.enums import Category


@dataclass
class NormalizedItem:
    """정규화된 평가 항목"""
    category: Category
    item: str
    value: Optional[str] = None
    score: int = 0
    max_score: int = 0
    confidence: float = 1.0
    source: str = ""
    evidence: str = ""


@dataclass
class NormalizedData:
    """정규화된 전체 데이터"""
    items: list[NormalizedItem] = field(default_factory=list)
    raw_goplus: dict = field(default_factory=dict)
    raw_etherscan: dict = field(default_factory=dict)

    def get_items_by_category(self, category: Category) -> list[NormalizedItem]:
        return [item for item in self.items if item.category == category]


class EVMNormalizer:
    """EVM 체인 데이터 정규화"""

    def normalize(
        self,
        goplus_data: Optional[dict],
        etherscan_data: Optional[dict],
    ) -> NormalizedData:
        """GoPlus + Etherscan 데이터를 정규화"""
        goplus = parse_goplus_response(goplus_data) if goplus_data else {}
        etherscan = parse_etherscan_response(etherscan_data) if etherscan_data else {}

        items = []

        # 1. 코드 보안 (Code Security) - 45점
        items.extend(self._normalize_code_security(goplus, etherscan))

        # 2. 권한 및 중앙화 (Permission) - 30점
        items.extend(self._normalize_permission(goplus, etherscan))

        # 3. 토큰 안전성 (Token Safety) - 25점
        items.extend(self._normalize_token_safety(goplus))

        return NormalizedData(
            items=items,
            raw_goplus=goplus,
            raw_etherscan=etherscan,
        )

    def _normalize_code_security(
        self, goplus: dict, etherscan: dict
    ) -> list[NormalizedItem]:
        """코드 보안 항목 정규화"""
        items = []

        # 소스코드 공개 (5점)
        is_verified = etherscan.get("is_verified", False)
        is_open_source = goplus.get("is_open_source")

        source_verified = is_verified or is_open_source
        items.append(NormalizedItem(
            category=Category.CODE_SECURITY,
            item="source_verified",
            value=str(source_verified),
            score=5 if source_verified else 0,
            max_score=5,
            confidence=1.0 if etherscan else 0.8,
            source="etherscan" if etherscan else "goplus",
            evidence=f"verified={is_verified}, open_source={is_open_source}",
        ))

        # 감사 여부 (10점) - GoPlus/Etherscan에서 직접 제공 안 함, 추후 Web Search로 보강
        items.append(NormalizedItem(
            category=Category.CODE_SECURITY,
            item="audit_exists",
            value="unknown",
            score=0,  # 데이터 없으면 0점
            max_score=10,
            confidence=0.0,
            source="pending",
            evidence="Requires web search for audit reports",
        ))

        # 감사 업체 신뢰도 (5점) - 추후 Web Search로 보강
        items.append(NormalizedItem(
            category=Category.CODE_SECURITY,
            item="audit_tier",
            value="unknown",
            score=0,
            max_score=5,
            confidence=0.0,
            source="pending",
            evidence="Requires audit report analysis",
        ))

        # 감사 범위/최신성 (5점) - 추후 보강
        items.append(NormalizedItem(
            category=Category.CODE_SECURITY,
            item="audit_coverage",
            value="unknown",
            score=0,
            max_score=5,
            confidence=0.0,
            source="pending",
            evidence="Requires audit report analysis",
        ))

        # 알려진 취약점 (8점) - 추후 Rekt DB로 보강
        items.append(NormalizedItem(
            category=Category.CODE_SECURITY,
            item="known_vulnerabilities",
            value="unknown",
            score=4,  # 데이터 없으면 중간 점수
            max_score=8,
            confidence=0.0,
            source="pending",
            evidence="Requires Rekt DB / Web Search",
        ))

        # 코드 품질 (3점) - 컨트랙트 이름, 컴파일러 버전 등으로 간접 평가
        has_contract_name = bool(etherscan.get("contract_name"))
        items.append(NormalizedItem(
            category=Category.CODE_SECURITY,
            item="code_quality",
            value=str(has_contract_name),
            score=2 if has_contract_name else 0,
            max_score=3,
            confidence=0.5,
            source="etherscan",
            evidence=f"contract_name={etherscan.get('contract_name')}",
        ))

        # 개발 활동 (3점) - 추후 GitHub API로 보강
        items.append(NormalizedItem(
            category=Category.CODE_SECURITY,
            item="dev_activity",
            value="unknown",
            score=0,
            max_score=3,
            confidence=0.0,
            source="pending",
            evidence="Requires GitHub API",
        ))

        # 버그 바운티 (3점) - 추후 Immunefi로 보강
        items.append(NormalizedItem(
            category=Category.CODE_SECURITY,
            item="bug_bounty",
            value="unknown",
            score=0,
            max_score=3,
            confidence=0.0,
            source="pending",
            evidence="Requires Immunefi / Web Search",
        ))

        # 인시던트 대응 (3점) - 추후 보강
        items.append(NormalizedItem(
            category=Category.CODE_SECURITY,
            item="incident_response",
            value="unknown",
            score=1,  # 중간값
            max_score=3,
            confidence=0.0,
            source="pending",
            evidence="Requires incident history analysis",
        ))

        return items

    def _normalize_permission(
        self, goplus: dict, etherscan: dict
    ) -> list[NormalizedItem]:
        """권한 및 중앙화 항목 정규화"""
        items = []

        # Owner 권한 범위 (8점)
        hidden_owner = goplus.get("hidden_owner")
        owner_change_balance = goplus.get("owner_change_balance")
        can_take_back = goplus.get("can_take_back_ownership")

        owner_risk_count = sum([
            hidden_owner is True,
            owner_change_balance is True,
            can_take_back is True,
        ])

        owner_score = max(0, 8 - owner_risk_count * 3)
        items.append(NormalizedItem(
            category=Category.PERMISSION,
            item="owner_authority",
            value=f"risk_count={owner_risk_count}",
            score=owner_score,
            max_score=8,
            confidence=0.9 if goplus else 0.0,
            source="goplus",
            evidence=f"hidden_owner={hidden_owner}, owner_change_balance={owner_change_balance}, can_take_back={can_take_back}",
        ))

        # 업그레이드 가능성 (6점)
        is_proxy = goplus.get("is_proxy") or etherscan.get("is_proxy")
        items.append(NormalizedItem(
            category=Category.PERMISSION,
            item="upgradeable",
            value=str(is_proxy),
            score=0 if is_proxy else 6,
            max_score=6,
            confidence=0.9,
            source="goplus/etherscan",
            evidence=f"is_proxy={is_proxy}",
        ))

        # 멀티시그 보호 (6점) - GoPlus에서 직접 제공 안 함
        items.append(NormalizedItem(
            category=Category.PERMISSION,
            item="multisig",
            value="unknown",
            score=3,  # 중간값
            max_score=6,
            confidence=0.0,
            source="pending",
            evidence="Requires Gnosis Safe API / Web Search",
        ))

        # 소유권 포기 (4점)
        owner_address = goplus.get("owner_address")
        is_renounced = owner_address == "0x0000000000000000000000000000000000000000" if owner_address else None

        items.append(NormalizedItem(
            category=Category.PERMISSION,
            item="ownership_renounced",
            value=str(is_renounced) if is_renounced is not None else "unknown",
            score=4 if is_renounced else 0,
            max_score=4,
            confidence=0.9 if owner_address else 0.0,
            source="goplus",
            evidence=f"owner_address={owner_address}",
        ))

        # 민트/번 권한 (6점)
        is_mintable = goplus.get("is_mintable")
        items.append(NormalizedItem(
            category=Category.PERMISSION,
            item="mint_burn_authority",
            value=str(is_mintable),
            score=0 if is_mintable else 6,
            max_score=6,
            confidence=0.9 if goplus else 0.0,
            source="goplus",
            evidence=f"is_mintable={is_mintable}",
        ))

        return items

    def _normalize_token_safety(self, goplus: dict) -> list[NormalizedItem]:
        """토큰 안전성 항목 정규화"""
        items = []

        # 허니팟 여부 (8점)
        is_honeypot = goplus.get("is_honeypot")
        items.append(NormalizedItem(
            category=Category.TOKEN_SAFETY,
            item="honeypot",
            value=str(is_honeypot),
            score=0 if is_honeypot else 8,
            max_score=8,
            confidence=0.95 if goplus else 0.0,
            source="goplus",
            evidence=f"is_honeypot={is_honeypot}",
        ))

        # 숨겨진 거래세 (4점)
        buy_tax = goplus.get("buy_tax")
        sell_tax = goplus.get("sell_tax")

        max_tax = max(buy_tax or 0, sell_tax or 0)
        if max_tax > 0.1:  # 10% 이상
            tax_score = 0
        elif max_tax > 0.05:  # 5-10%
            tax_score = 2
        elif max_tax > 0:
            tax_score = 3
        else:
            tax_score = 4

        items.append(NormalizedItem(
            category=Category.TOKEN_SAFETY,
            item="hidden_tax",
            value=f"buy={buy_tax}, sell={sell_tax}",
            score=tax_score,
            max_score=4,
            confidence=0.9 if goplus else 0.0,
            source="goplus",
            evidence=f"buy_tax={buy_tax}, sell_tax={sell_tax}",
        ))

        # 블랙리스트 기능 (3점)
        is_blacklisted = goplus.get("is_blacklisted")
        items.append(NormalizedItem(
            category=Category.TOKEN_SAFETY,
            item="blacklist",
            value=str(is_blacklisted),
            score=0 if is_blacklisted else 3,
            max_score=3,
            confidence=0.9 if goplus else 0.0,
            source="goplus",
            evidence=f"is_blacklisted={is_blacklisted}",
        ))

        # 화이트리스트 제한 (3점)
        is_whitelisted = goplus.get("is_whitelisted")
        items.append(NormalizedItem(
            category=Category.TOKEN_SAFETY,
            item="whitelist",
            value=str(is_whitelisted),
            score=0 if is_whitelisted else 3,
            max_score=3,
            confidence=0.9 if goplus else 0.0,
            source="goplus",
            evidence=f"is_whitelisted={is_whitelisted}",
        ))

        # 전송 일시정지 (3점)
        transfer_pausable = goplus.get("transfer_pausable")
        items.append(NormalizedItem(
            category=Category.TOKEN_SAFETY,
            item="pausable",
            value=str(transfer_pausable),
            score=0 if transfer_pausable else 3,
            max_score=3,
            confidence=0.9 if goplus else 0.0,
            source="goplus",
            evidence=f"transfer_pausable={transfer_pausable}",
        ))

        # 숨겨진 민트 (4점)
        is_mintable = goplus.get("is_mintable")
        hidden_owner = goplus.get("hidden_owner")
        # 숨겨진 owner + mintable = 숨겨진 민트 위험
        hidden_mint_risk = is_mintable and hidden_owner

        items.append(NormalizedItem(
            category=Category.TOKEN_SAFETY,
            item="hidden_mint",
            value=str(hidden_mint_risk),
            score=0 if hidden_mint_risk else 4,
            max_score=4,
            confidence=0.85 if goplus else 0.0,
            source="goplus",
            evidence=f"is_mintable={is_mintable}, hidden_owner={hidden_owner}",
        ))

        return items
