"""Flag Detector

치명적 리스크 및 경고 플래그 판별
"""

from ..models.enums import CriticalFlag, WarningFlag
from ..normalizers.evm_normalizer import NormalizedData


class FlagDetector:
    """리스크 플래그 판별기"""

    def detect(self, normalized: NormalizedData) -> dict:
        """플래그 판별"""
        critical_flags = []
        warning_flags = []

        goplus = normalized.raw_goplus
        etherscan = normalized.raw_etherscan

        # === 치명적 리스크 (Critical Flags) ===

        # HONEYPOT: 허니팟 확인됨
        if goplus.get("is_honeypot") is True:
            critical_flags.append(CriticalFlag.HONEYPOT)

        # HIDDEN_MINT: 숨겨진 민트 함수 존재
        if goplus.get("is_mintable") is True and goplus.get("hidden_owner") is True:
            critical_flags.append(CriticalFlag.HIDDEN_MINT)

        # HIGH_TAX: 거래세 > 10%
        buy_tax = goplus.get("buy_tax") or 0
        sell_tax = goplus.get("sell_tax") or 0
        if buy_tax > 0.1 or sell_tax > 0.1:
            critical_flags.append(CriticalFlag.HIGH_TAX)

        # NO_SOURCE: 소스코드 미공개
        is_verified = etherscan.get("is_verified", False)
        is_open_source = goplus.get("is_open_source")
        if not is_verified and is_open_source is False:
            critical_flags.append(CriticalFlag.NO_SOURCE)

        # === 경고 리스크 (Warning Flags) ===

        # PROXY_UPGRADEABLE: 업그레이드 가능 컨트랙트
        if goplus.get("is_proxy") is True or etherscan.get("is_proxy") is True:
            warning_flags.append(WarningFlag.PROXY_UPGRADEABLE)

        # CENTRALIZED_OWNER: 단일 Owner, 멀티시그 없음
        owner_address = goplus.get("owner_address")
        if owner_address and owner_address != "0x0000000000000000000000000000000000000000":
            # 멀티시그 여부는 추후 Gnosis Safe API로 확인
            # 일단 owner가 있으면 경고
            if goplus.get("hidden_owner") is True or goplus.get("can_take_back_ownership") is True:
                warning_flags.append(WarningFlag.CENTRALIZED_OWNER)

        return {
            "critical_flags": [f.value for f in critical_flags],
            "warning_flags": [f.value for f in warning_flags],
            "critical_count": len(critical_flags),
            "warning_count": len(warning_flags),
        }

    def calculate_penalty(self, flags: dict) -> int:
        """경고 플래그에 따른 점수 패널티 계산"""
        penalty = 0

        warning_flags = flags.get("warning_flags", [])

        if WarningFlag.PROXY_UPGRADEABLE.value in warning_flags:
            penalty += 5

        if WarningFlag.CENTRALIZED_OWNER.value in warning_flags:
            penalty += 5

        if WarningFlag.LOW_AUDIT_COVERAGE.value in warning_flags:
            penalty += 3

        if WarningFlag.STALE_AUDIT.value in warning_flags:
            penalty += 3

        return penalty
