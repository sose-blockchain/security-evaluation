"""Token Evaluator Service

토큰 보안 평가 오케스트레이터
"""

from typing import Optional

from ..models.enums import Chain
from ..models.score import EvaluationResult
from ..collectors.goplus import GoPlusCollector, parse_goplus_response
from ..collectors.etherscan import EtherscanCollector, parse_etherscan_response
from ..normalizers.evm_normalizer import EVMNormalizer
from ..evaluators.score_calculator import ScoreCalculator
from ..evaluators.flag_detector import FlagDetector
from ..evaluators.grade_mapper import GradeMapper


class TokenEvaluator:
    """토큰 보안 평가 서비스"""

    def __init__(self):
        self.goplus = GoPlusCollector()
        self.etherscan = EtherscanCollector()
        self.normalizer = EVMNormalizer()
        self.score_calculator = ScoreCalculator()
        self.flag_detector = FlagDetector()
        self.grade_mapper = GradeMapper()

    async def evaluate(
        self,
        chain: Chain,
        contract_address: str,
        symbol: Optional[str] = None,
        name: Optional[str] = None,
    ) -> EvaluationResult:
        """토큰 보안 평가 실행"""

        # 1. 데이터 수집
        goplus_data = await self.goplus.get_token_security(chain, contract_address)
        etherscan_data = await self.etherscan.get_contract_source(chain, contract_address)

        # GoPlus에서 토큰 정보 추출
        goplus_parsed = parse_goplus_response(goplus_data) if goplus_data else {}
        token_symbol = symbol or goplus_parsed.get("token_symbol") or "UNKNOWN"
        token_name = name or goplus_parsed.get("token_name") or "Unknown Token"

        # 2. 정규화
        normalized = self.normalizer.normalize(goplus_data, etherscan_data)

        # 3. 점수 계산
        scores = self.score_calculator.calculate(normalized)

        # 4. 플래그 판별
        flags = self.flag_detector.detect(normalized)
        penalty = self.flag_detector.calculate_penalty(flags)

        # 5. 등급 결정
        grade_result = self.grade_mapper.map_grade(
            total_score=scores["total_score"],
            critical_flags=flags["critical_flags"],
            penalty=penalty,
        )

        # 6. 결과 조합
        return EvaluationResult(
            asset_symbol=token_symbol,
            asset_name=token_name,
            chain=chain.value,
            contract_address=contract_address,
            total_score=grade_result["adjusted_score"],
            grade=grade_result["grade"],
            code_security_score=scores["categories"]["code_security"]["score"],
            permission_score=scores["categories"]["permission"]["score"],
            token_safety_score=scores["categories"]["token_safety"]["score"],
            critical_flags=flags["critical_flags"],
            warning_flags=flags["warning_flags"],
            details={
                "scores": scores,
                "flags": flags,
                "grade_info": grade_result,
                "raw_goplus": normalized.raw_goplus,
                "raw_etherscan": normalized.raw_etherscan,
            },
        )

    async def close(self):
        """리소스 정리"""
        await self.goplus.close()
        await self.etherscan.close()


async def evaluate_token(
    chain: Chain,
    contract_address: str,
    symbol: Optional[str] = None,
    name: Optional[str] = None,
) -> EvaluationResult:
    """토큰 평가 단축 함수"""
    evaluator = TokenEvaluator()
    try:
        return await evaluator.evaluate(chain, contract_address, symbol, name)
    finally:
        await evaluator.close()
