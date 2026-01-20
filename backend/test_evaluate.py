"""
5개 토큰 통합 테스트 스크립트

실행: python test_evaluate.py
"""

import asyncio
import json
from app.models.enums import Chain
from app.services.evaluator import TokenEvaluator


# 테스트 대상 토큰 5개 (Ethereum Mainnet)
TEST_TOKENS = [
    {
        "symbol": "USDT",
        "name": "Tether USD",
        "chain": Chain.ETHEREUM,
        "contract_address": "0xdAC17F958D2ee523a2206206994597C13D831ec7",
    },
    {
        "symbol": "USDC",
        "name": "USD Coin",
        "chain": Chain.ETHEREUM,
        "contract_address": "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48",
    },
    {
        "symbol": "LINK",
        "name": "Chainlink",
        "chain": Chain.ETHEREUM,
        "contract_address": "0x514910771AF9Ca656af840dff83E8264EcF986CA",
    },
    {
        "symbol": "UNI",
        "name": "Uniswap",
        "chain": Chain.ETHEREUM,
        "contract_address": "0x1f9840a85d5aF5bf1D1762F925BDADdC4201F984",
    },
    {
        "symbol": "SHIB",
        "name": "Shiba Inu",
        "chain": Chain.ETHEREUM,
        "contract_address": "0x95aD61b0a150d79219dCF64E1E6Cc01f0B64C4cE",
    },
]


async def main():
    print("=" * 60)
    print("Security Evaluation - 5 Token Test")
    print("=" * 60)

    evaluator = TokenEvaluator()
    results = []

    try:
        for token in TEST_TOKENS:
            print(f"\n[{token['symbol']}] Evaluating {token['name']}...")

            result = await evaluator.evaluate(
                chain=token["chain"],
                contract_address=token["contract_address"],
                symbol=token["symbol"],
                name=token["name"],
            )

            results.append(result)

            print(f"  Total Score: {result.total_score}/100")
            print(f"  Grade: {result.grade}")
            print(f"  Code Security: {result.code_security_score}/45")
            print(f"  Permission: {result.permission_score}/30")
            print(f"  Token Safety: {result.token_safety_score}/25")

            if result.critical_flags:
                print(f"  Critical Flags: {result.critical_flags}")
            if result.warning_flags:
                print(f"  Warning Flags: {result.warning_flags}")

    finally:
        await evaluator.close()

    # 결과 요약
    print("\n" + "=" * 60)
    print("Summary")
    print("=" * 60)
    print(f"{'Token':<10} {'Score':>6} {'Grade':>6} {'Critical':>10} {'Warning':>10}")
    print("-" * 60)

    for r in results:
        print(
            f"{r.asset_symbol:<10} {r.total_score:>6} {r.grade:>6} "
            f"{len(r.critical_flags):>10} {len(r.warning_flags):>10}"
        )

    # JSON 출력 (상세)
    print("\n" + "=" * 60)
    print("Detailed Results (JSON)")
    print("=" * 60)

    for r in results:
        print(f"\n--- {r.asset_symbol} ---")
        output = {
            "symbol": r.asset_symbol,
            "name": r.asset_name,
            "chain": r.chain,
            "contract_address": r.contract_address,
            "total_score": r.total_score,
            "grade": r.grade,
            "code_security_score": r.code_security_score,
            "permission_score": r.permission_score,
            "token_safety_score": r.token_safety_score,
            "critical_flags": r.critical_flags,
            "warning_flags": r.warning_flags,
        }
        print(json.dumps(output, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
