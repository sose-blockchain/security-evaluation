# 디지털 자산 보안 평가 - 외부 서비스 가이드

> 이 문서는 디지털 자산(코인/토큰) 보안 평가 시스템 구축에 활용할 수 있는 외부 서비스들을 정리한 것입니다.

---

## 목차

1. [서비스 요약표](#서비스-요약표)
2. [카테고리 1: 블록체인 Explorer/API](#카테고리-1-블록체인-explorerapi)
3. [카테고리 2: 보안 인텔리전스 API](#카테고리-2-보안-인텔리전스-api)
4. [카테고리 3: 감사/리포트 데이터](#카테고리-3-감사리포트-데이터)
5. [카테고리 4: 보안 분석 도구/스킬](#카테고리-4-보안-분석-도구스킬)

---

## 서비스 요약표

### Explorer/API 서비스

| 서비스 | 주요 기능 | 지원 체인 | 가격 | 평가 활용 |
|--------|----------|----------|------|----------|
| **Etherscan V2** | 멀티체인 통합 API | 60+ | 무료~$899/월 | 컨트랙트 소스, 트랜잭션, 검증 |
| **Blockscout** | 오픈소스 탐색기 | 3,000+ | 무료(셀프호스팅) | 컨트랙트 정보, Etherscan 호환 |
| **Routescan** | 멀티체인 탐색기 | 170+ | 무료+ | Etherscan 호환 API |
| **GoldRush** | 통합 데이터 API | 200+ | $0~$250/월 | 잔액, 트랜잭션, NFT |
| **Moralis** | Web3 데이터 플랫폼 | 30+ | 무료~$490/월 | 지갑, 토큰, DeFi 데이터 |
| **Chainbase** | 데이터 인프라 | 15+ | 무료~$99/월 | 토큰, NFT, 도메인 |

### 보안 인텔리전스 API

| 서비스 | 주요 기능 | 가격 | 평가 활용 |
|--------|----------|------|----------|
| **GoPlus Security** | 토큰/주소/NFT 보안 분석 | 무료 | 허니팟, 거래세, 블랙리스트, 민트 |

### 감사/리포트 데이터

| 서비스 | 주요 기능 | API 제공 | 가격 | 평가 활용 |
|--------|----------|---------|------|----------|
| **CertiK** | 감사, Skynet 점수 | 유료 API | 문의 | 보안 점수, 감사 이력 |
| **DeFiSafety** | 프로토콜 품질 평가 | 유료 API | $400~$1,600/월 | 개발 프로세스, 감사 상태 |
| **Rekt/De.Fi** | 해킹 데이터베이스 | GraphQL | 크레딧 기반 | 해킹 이력, 공격 벡터 |
| **Immunefi** | 버그 바운티 | 비공식 | 무료 | 바운티 프로그램, 보안 투자 |
| **Sherlock** | 감사 마켓플레이스 | 온체인 API | - | 감사 보고서, 보험 |
| **DeFiLlama** | DeFi 분석 | REST API | 무료~$300/월 | TVL, 해킹 DB, 감사 정보 |

### 보안 분석 도구

| 도구 | 유형 | 가격 | 평가 활용 |
|------|------|------|----------|
| **Slither** | 정적 분석 | 무료 | 99+ 취약점 탐지 |
| **Mythril** | 심볼릭 실행 | 무료 | SWC 기반 취약점 |
| **Securify2** | 정적 분석(Datalog) | 무료 | 37개 보안 패턴 |
| **Semgrep** | 패턴 매칭 | 무료 | 커스텀 룰셋 |
| **Echidna** | 퍼징 | 무료 | 속성 기반 테스트 |
| **Medusa** | 병렬 퍼징 | 무료 | 대규모 퍼징 |
| **Certora** | 형식 검증 | 무료~유료 | 수학적 증명 |
| **SolidityScan** | 클라우드 스캐너 | $29.99~$499.99 | ThreatScore API |
| **ChainGPT** | AI 감사 | 크레딧 기반 | 빠른 AI 감사 |
| **Trail of Bits Skills** | Claude Code 플러그인 | 무료 | 취약점 스캐너, 코드 성숙도 |

---

## 카테고리 1: 블록체인 Explorer/API

### 1.1 Etherscan V2

#### 서비스 소개
Etherscan은 이더리움 및 EVM 호환 체인을 위한 선도적인 블록체인 탐색기입니다. V2에서는 **단일 API 키로 60개 이상의 체인**에 접근할 수 있습니다.

#### 주요 기능
- 계정/트랜잭션/블록 데이터 조회
- 컨트랙트 소스코드 조회 및 검증
- 토큰 전송 및 잔액 조회
- 가스 가격 추적
- PRO 엔드포인트 (과거 데이터, 통계)

#### 지원 체인 (60+)
Ethereum, Polygon, Arbitrum, Base, Optimism, BSC, Avalanche, Linea, Blast, Scroll 등

#### 가격
| 플랜 | 가격 | 요청/초 | 요청/일 |
|------|------|---------|---------|
| Free | $0 | 3 | 100,000 |
| Standard | $199/월 | 10 | 200,000 |
| Advanced | $299/월 | 20 | 500,000 |
| Pro Plus | $899/월 | 30 | 1,500,000 |

#### 평가 항목 매핑
- **소스코드 검증**: 컨트랙트 공개 여부 확인
- **트랜잭션 분석**: 소유권 이전, 민트 이력 확인
- **토큰 정보**: 홀더 분포, 전송 패턴

#### 통합 방법
```bash
# API 요청 예시
curl "https://api.etherscan.io/v2/api?chainid=1&module=account&action=balance&address=0x...&apikey=YOUR_KEY"
```

#### 공식 링크
- 문서: https://docs.etherscan.io/etherscan-v2
- 가격: https://etherscan.io/apis

---

### 1.2 Blockscout

#### 서비스 소개
Blockscout는 **오픈소스** EVM 블록체인 탐색기로, 3,000개 이상의 체인에서 사용됩니다. 셀프 호스팅 또는 호스팅 서비스(EaaS)로 이용 가능합니다.

#### 주요 기능
- REST API, RPC API (Etherscan 호환), GraphQL API
- 스마트 컨트랙트 검증
- 토큰/NFT 데이터
- 내부 트랜잭션 추적

#### 지원 체인
Ethereum, Optimism, Base, Arbitrum, Polygon, Gnosis, zkSync 등 3,000+ 체인

#### 가격
- **셀프 호스팅**: 무료 (인프라 비용 별도)
- **EaaS (호스팅)**: 문의 필요

#### API 요청 제한
| API 키 타입 | 요청/초 |
|------------|--------|
| 없음 | 5 |
| 개별 API 키 | 10 |
| 화이트리스트 IP | 25 |

#### 평가 항목 매핑
- Etherscan과 동일한 데이터 접근 가능
- Etherscan 미지원 체인의 대안

#### 통합 방법
```bash
# Etherscan 호환 API
curl "https://eth.blockscout.com/api?module=account&action=balance&address=0x..."
```

#### 공식 링크
- 문서: https://docs.blockscout.com
- GitHub: https://github.com/blockscout/blockscout
- 체인 목록: https://chains.blockscout.com

---

### 1.3 Routescan

#### 서비스 소개
Routescan은 **170개 이상의 블록체인**을 지원하는 멀티체인 탐색기로, Etherscan 호환 API를 제공합니다.

#### 주요 기능
- Etherscan 호환 API 엔드포인트
- 다양한 EVM 체인 지원
- Explorer as a Service (EaaS)

#### 지원 체인
Ethereum, Avalanche, Base, OP Mainnet, zkSync, Arbitrum, Metis, Boba 등

#### 가격
- 기본: 무료
- 유료 플랜: RPS 증가 필요시 구매

#### 평가 항목 매핑
- Etherscan/Blockscout 미지원 체인 대안
- 특히 Avalanche 생태계에 강점

#### 공식 링크
- 문서: https://routescan.io/documentation
- Snowtrace (Avalanche): https://snowtrace.dev

---

### 1.4 GoldRush (구 Covalent)

#### 서비스 소개
GoldRush는 **200개 이상의 블록체인**에서 통합된 데이터 API를 제공하는 플랫폼입니다. 2024년 Covalent에서 리브랜딩되었습니다.

#### 주요 기능
- **Foundational API**: 잔액, 트랜잭션, NFT, 토큰 데이터
- **Streaming API (Beta)**: 실시간 WebSocket 데이터
- 히스토리 데이터 및 가격 정보
- SDK 제공 (TypeScript, Python)

#### 지원 체인 (200+)
Ethereum, Polygon, BSC, Avalanche, Arbitrum, Base, Solana, Bitcoin 등

#### 가격
| 플랜 | 가격 | API 크레딧 | RPS |
|------|------|-----------|-----|
| 14일 체험 | $0 | 25,000 | 4 |
| Professional | $250/월 | 300,000 | 50 |
| Inner Circle | 커스텀 | 커스텀 | 100+ |

#### 평가 항목 매핑
- **지갑 분석**: 토큰 홀더 분포, 대량 보유자 식별
- **트랜잭션 패턴**: 비정상 거래 탐지
- **가격 히스토리**: 과거 가격 변동 분석

#### 통합 방법
```typescript
import { GoldRushClient } from "@covalenthq/client-sdk";
const client = new GoldRushClient("YOUR_API_KEY");
const resp = await client.BalanceService.getTokenBalancesForWalletAddress("eth-mainnet", "0x...");
```

#### 공식 링크
- 문서: https://goldrush.dev/docs
- 가격: https://goldrush.dev/pricing

---

### 1.5 Moralis

#### 서비스 소개
Moralis는 **30개 이상의 블록체인**에서 인덱싱된 데이터를 제공하는 기업급 Web3 API 플랫폼입니다.

#### 주요 기능
- **Wallet API**: 지갑 잔액, 토큰, NFT, 트랜잭션
- **Token API**: 토큰 메타데이터, 전송, 가격
- **NFT API**: NFT 메타데이터, 소유자, 거래
- **DeFi API**: 유동성 풀, 포지션
- **Streams API**: 실시간 웹훅 알림

#### 지원 체인
Ethereum, Polygon, BSC, Arbitrum, Base, Optimism, Avalanche, Fantom, Linea 등 30+

#### 가격
| 플랜 | 가격 | Compute Units |
|------|------|---------------|
| Free | $0 | 40,000/일 |
| Starter | $49/월 | 200만/월 |
| Pro | $199/월 | 1억/월 |
| Business | $490/월 | 5억/월 |

#### 평가 항목 매핑
- **토큰 홀더 분석**: 상위 홀더, 분포도
- **거래 패턴**: 봇 거래, 워시 트레이딩 탐지
- **DeFi 포지션**: LP 토큰, 스테이킹 분석

#### 통합 방법
```javascript
import Moralis from "moralis";
await Moralis.start({ apiKey: "YOUR_API_KEY" });
const balance = await Moralis.EvmApi.token.getTokenPrice({ address: "0x..." });
```

#### 공식 링크
- 문서: https://docs.moralis.com
- 가격: https://moralis.com/pricing

---

### 1.6 Chainbase

#### 서비스 소개
Chainbase는 Web3 데이터 인프라 플랫폼으로, 인덱싱 없이 즉시 멀티체인 데이터에 접근할 수 있습니다.

#### 주요 기능
- **Balance API**: 지갑 잔액
- **Token API**: 토큰 메타데이터, 가격
- **NFT API**: NFT 메타데이터, 소유자
- **Domain API**: ENS 도메인 조회
- **SQL API**: 커스텀 SQL 쿼리

#### 지원 체인
Ethereum, Polygon, BSC, Avalanche, Arbitrum, Optimism, Base, zkSync, Merlin 등

#### 가격
| 플랜 | 가격 | 요청/초 |
|------|------|--------|
| Free | $0 | 2 |
| Developer | $99/월 | 10 |
| Enterprise | 문의 | 커스텀 |

#### 평가 항목 매핑
- 기본 토큰/NFT 데이터 조회
- ENS 도메인 분석
- SQL 기반 커스텀 분석

#### 통합 방법
```javascript
fetch("https://api.chainbase.online/v1/token/metadata?chain_id=1&contract_address=0x...", {
  headers: { "x-api-key": "YOUR_API_KEY" }
});
```

#### 공식 링크
- 문서: https://docs.chainbase.com
- 가격: https://platform.chainbase.com/pricing

---

## 카테고리 2: 보안 인텔리전스 API

### 2.1 GoPlus Security

#### 서비스 소개
GoPlus Security는 Web3 보안을 위한 **실시간 자동화 보안 탐지 API**를 제공합니다. 토큰, 주소, NFT, dApp 등의 보안 리스크를 분석합니다.

#### 주요 API
| API | 설명 |
|-----|------|
| **Token Security API** | 토큰 보안 분석 (허니팟, 세금, 민트 등) |
| **Malicious Address API** | 악성 주소 탐지 |
| **NFT Security API** | NFT 보안 평가 |
| **Approval Security API** | 토큰 승인 위험 분석 |
| **Phishing Site Detection** | 피싱 사이트 탐지 |
| **Rug-Pull Detection (Beta)** | 러그풀 위험 분석 |
| **Transaction Simulation** | 트랜잭션 사전 시뮬레이션 |

#### 지원 체인 (35+)
Ethereum, BSC, Polygon, Arbitrum, Optimism, Avalanche, Base, Solana, Tron, zkSync 등

#### 가격
- **무료**: API 키 발급 후 사용
- 요청 제한: 과도한 요청 시 제한 (구체적 한도 미공개)

#### 평가 항목 매핑

| 평가 항목 | GoPlus 파라미터 | 설명 |
|----------|----------------|------|
| 허니팟 | `is_honeypot` | 매도 불가능 토큰 |
| 거래세 | `buy_tax`, `sell_tax` | 숨겨진 세금 |
| 블랙리스트 | `is_blacklisted` | 주소 블랙리스트 |
| 화이트리스트 | `is_whitelisted` | 거래 제한 |
| 민트 가능 | `is_mintable` | 추가 발행 가능 |
| 프록시 | `is_proxy` | 업그레이드 가능 |
| 오픈소스 | `is_open_source` | 소스 공개 여부 |
| 소유자 숨김 | `hidden_owner` | 숨겨진 소유자 |
| 슬리페이지 수정 | `slippage_modifiable` | 슬리페이지 조작 가능 |
| 안티고래 | `is_anti_whale` | 대량 거래 제한 |
| 일시정지 | `transfer_pausable` | 전송 일시정지 가능 |

#### SDK 지원
- Go, Java, Node.js, Python, PHP

#### 통합 방법
```bash
# 토큰 보안 조회
curl "https://api.gopluslabs.io/api/v1/token_security/1?contract_addresses=0x..."
```

```python
# Python SDK
from goplus.token import Token
token = Token(api_key="YOUR_KEY")
result = token.token_security(chain_id="1", addresses=["0x..."])
```

#### 공식 링크
- 문서: https://docs.gopluslabs.io
- SDK: https://docs.gopluslabs.io/docs/goplus-sdk

---

## 카테고리 3: 감사/리포트 데이터

### 3.1 CertiK

#### 서비스 소개
CertiK는 2018년 Yale/Columbia 교수진이 설립한 **세계 최대 블록체인 보안 감사 기업**입니다. 5,893개 이상의 프로젝트를 감사했습니다.

#### 주요 제품
- **Skynet**: 실시간 보안 모니터링 및 점수
- **Smart Contract Audit**: 스마트 컨트랙트 감사
- **SkyInsights**: AML/CTF 규정 준수

#### Skynet 보안 점수 (6대 카테고리)
1. 코드 보안: 감사 이력, 범위, 최신성
2. 기초 건전성: 팀 검증, 거버넌스
3. 운영 회복력: 노드 안정성, 인시던트 대응
4. 거버넌스 강도: 분산화, 투자자 다양성
5. 시장 안정성: 변동성, 유동성
6. 커뮤니티 신뢰: 개발자 활동, 소셜 미디어

#### API 제공
| API | 설명 |
|-----|------|
| Skynet Security Score API | 프로젝트 보안 점수 |
| Token Scan API | 토큰 취약점 스캔 |
| SkyInsights API | AML/규정 준수 |

#### 가격
- 공개 가격표 없음 (문의 필요)
- 이메일: partnerships@certik.com

#### 평가 항목 매핑
- **감사 여부**: Skynet에서 감사 이력 확인
- **보안 점수**: 종합 보안 등급 (AAA~F)
- **토큰 위험**: 권한 남용, mint/burn 리스크

#### 공식 링크
- 웹사이트: https://www.certik.com
- Skynet: https://skynet.certik.com
- API 문서: https://api.certik-skynet.com/public-docs/

---

### 3.2 DeFiSafety

#### 서비스 소개
DeFiSafety는 DeFi 프로토콜의 **개발 프로세스 품질(PQR)**을 0-100점으로 평가하는 독립 평가 기관입니다. 340개 이상의 프로토콜, 24개 체인을 다룹니다.

#### 평가 카테고리
| 카테고리 | 가중치 | 평가 항목 |
|---------|--------|----------|
| 코드 & 팀 | 30% | 소스 공개, 팀 공개, 개발자 반응성 |
| 문서화 | 25% | 화이트페이퍼, 아키텍처 문서 |
| 테스트 | 55% | 코드 커버리지, 테스트 리포트 |
| 보안 | 85% | 감사, 버그 바운티, 모니터링 |
| 접근 제어 | 20% | 어드민 권한, 변경 프로세스 |
| 오라클 | 10% | 데이터 소스, 취약점 |

#### API 가격
| 플랜 | 가격 |
|------|------|
| Protocol Scores API | $400/월 |
| Chain Scores API | $300/월 |
| Enterprise | $1,600/월 |

#### 평가 항목 매핑
- **팀 공개**: 익명 vs 공개 팀
- **테스트 커버리지**: 코드 품질 지표
- **감사 상태**: 감사 이력 및 적용 범위

#### 공식 링크
- 웹사이트: https://www.defisafety.com
- 문서: https://defisafety.com/documentation-09

---

### 3.3 Rekt.news / De.Fi Rekt Database

#### 서비스 소개
Rekt.news는 DeFi 해킹 및 스캠 사건을 다루는 뉴스 플랫폼입니다. De.Fi에서 **Rekt Database**로 체계화하여 제공합니다.

#### 해킹 유형 분류
- Rug Pull
- Flash Loan Attack
- Exploit
- Logic Bug
- Bank Run

#### API 제공
- **GraphQL API**: `https://public-api.de.fi/graphql`
- 인증: API 키 필요 (sales@de.fi 문의)
- 요청당 3 크레딧, 분당 100회 제한

#### 평가 항목 매핑
- **해킹 이력**: 과거 해킹 여부 확인 → 자동 F등급 후보
- **공격 벡터**: 유사 취약점 패턴 분석
- **피해 규모**: 손실 금액 기록

#### 공식 링크
- Rekt.news: https://rekt.news
- Rekt Database: https://de.fi/rekt-database
- API 문서: https://docs.de.fi/api/api

---

### 3.4 Immunefi

#### 서비스 소개
Immunefi는 **Web3 최대 버그 바운티 플랫폼**으로, 400개 이상의 프로젝트가 이용합니다. $1.25억 이상의 바운티를 지급했습니다.

#### 주요 특징
- 45,000명 이상의 보안 연구자
- 평균 12일 내 첫 취약점 발견
- 80% 프로젝트가 이전 감사에서 놓친 취약점 발견

#### API 제공
- **공식 API**: 제한적 (완전한 REST API 없음)
- **비공식 API**: GitHub 리포지토리 활용
  - https://github.com/infosec-us-team/immunefi-bug-bounty-programs-unofficial

#### 평가 항목 매핑
- **버그 바운티 존재**: 보안 투자 지표
- **바운티 금액**: 프로젝트 보안 중요도
- **Vault 프로그램**: 온체인 자금 증명

#### 공식 링크
- 웹사이트: https://immunefi.com
- 버그 바운티: https://immunefi.com/bug-bounty

---

### 3.5 Sherlock

#### 서비스 소개
Sherlock는 **감사 마켓플레이스 + 보험 프로토콜**을 결합한 Web3 보안 플랫폼입니다. 감사된 컨트랙트에 최대 $500,000까지 보험을 제공합니다.

#### 주요 특징
- 경쟁적 감사 마켓플레이스 (Watsons)
- 보호 커버리지 (보험)
- Sherlock AI (개발 중)

#### API 제공
- 온체인 컨트랙트 API (프로토콜 추가, 프리미엄 설정 등)
- 문서: https://docs.sherlock.xyz/developer/contract-reference

#### 평가 항목 매핑
- **감사 보고서**: 발견된 취약점 심각도
- **보험 가입**: 프로젝트 보안 신뢰도 지표

#### 공식 링크
- 웹사이트: https://sherlock.xyz
- 문서: https://docs.sherlock.xyz

---

### 3.6 DeFiLlama

#### 서비스 소개
DeFiLlama는 **최대 DeFi TVL 애그리게이터**로, 170개 이상 블록체인의 프로토콜 데이터를 제공합니다.

#### 주요 API
| 엔드포인트 | 설명 | 플랜 |
|-----------|------|------|
| `/protocols` | 모든 프로토콜 TVL | 무료 |
| `/tvl/{protocol}` | 특정 프로토콜 TVL | 무료 |
| `/api/hacks` | 해킹 데이터베이스 | Pro |
| `/api/emissions` | 토큰 언락 스케줄 | Pro |
| `/yields/pools` | Yield 풀 APY | Pro |

#### 가격
| 플랜 | 가격 | 특징 |
|------|------|------|
| Free | $0 | 기본 TVL, 수수료, 가격 |
| Pro Dashboard | $49/월 | 대시보드, CSV |
| API | $300/월 | 모든 엔드포인트 |

#### 평가 항목 매핑
- **TVL 추이**: 급격한 감소 = 보안 사고 신호
- **해킹 DB**: 역사적 해킹 패턴 학습
- **감사 정보**: 프로토콜 감사 기관 확인

#### 공식 링크
- 웹사이트: https://defillama.com
- API 문서: https://api-docs.defillama.com

---

## 카테고리 4: 보안 분석 도구/스킬

### 4.1 Slither

#### 도구 소개
Slither는 Trail of Bits에서 개발한 **Solidity/Vyper 정적 분석 프레임워크**입니다. 99개 이상의 취약점 탐지기를 제공합니다.

#### 주요 특징
- 컨트랙트당 1초 미만 분석
- 99.9% 공개 Solidity 코드 파싱
- Python API로 커스텀 분석 가능
- CI/CD 통합 지원

#### 탐지 취약점 (주요)
- 재진입 (Reentrancy)
- 초기화되지 않은 상태 변수
- 컨트롤된 delegatecall
- 임의의 ETH 전송
- tx.origin 사용

#### 설치 및 사용
```bash
# 설치
pip install slither-analyzer

# 사용
slither .
slither contract.sol --detect reentrancy-eth
```

#### CI/CD 통합
```yaml
# GitHub Actions
- uses: crytic/slither-action@v0.4.2
  with:
    fail-on: high
```

#### 평가 항목 매핑
- **코드 품질**: 탐지된 취약점 수/심각도
- **알려진 취약점**: 고위험 패턴 탐지

#### 공식 링크
- GitHub: https://github.com/crytic/slither
- 문서: https://crytic.github.io/slither/slither.html

---

### 4.2 Mythril

#### 도구 소개
Mythril은 ConsenSys Diligence에서 개발한 **심볼릭 실행 기반** EVM 보안 분석 도구입니다.

#### 주요 특징
- EVM 바이트코드 분석 (소스코드 없이도 가능)
- SMT Solver (Z3) 사용
- 온체인 컨트랙트 분석 지원

#### 탐지 취약점 (SWC 기준)
- SWC-101: Integer Overflow/Underflow
- SWC-105: Unprotected Ether Withdrawal
- SWC-107: Reentrancy
- SWC-112: Delegatecall to Untrusted Callee
- SWC-115: tx.origin Authorization

#### 설치 및 사용
```bash
# 설치
pip3 install mythril

# 사용
myth analyze contract.sol
myth analyze -a <address> --rpc-infura-mainnet
```

#### 제한사항
- 복잡한 컨트랙트에서 경로 폭발 문제
- Slither보다 분석 시간 오래 걸림
- False Positive 가능성

#### 공식 링크
- GitHub: https://github.com/ConsenSysDiligence/mythril
- 문서: https://mythril-classic.readthedocs.io

---

### 4.3 Securify2

#### 도구 소개
Securify2는 ETH Zurich에서 개발한 **Datalog 기반** 스마트 컨트랙트 보안 스캐너입니다. 37개의 보안 패턴을 지원합니다.

#### 탐지 취약점 (주요)
- TODAmount, TODReceiver (SWC-114)
- UnrestrictedWrite (SWC-124)
- DAO/Reentrancy (SWC-107)
- TxOrigin (SWC-115)
- UnhandledException

#### 설치 및 사용
```bash
# Docker 사용
docker build -t securify .
docker run -it -v <contract-dir>:/share securify /share/contract.sol
```

#### 제한사항
- import 포함 컨트랙트 분석 불가 (평면화 필요)
- Solidity 0.5.8+ 만 지원
- 최근 유지보수 활동 적음

#### 공식 링크
- GitHub: https://github.com/eth-sri/securify2

---

### 4.4 Semgrep (Solidity)

#### 도구 소개
Semgrep는 **패턴 매칭 기반** 오픈소스 정적 분석 도구입니다. Solidity용 커뮤니티 규칙셋이 있습니다.

#### 주요 규칙셋
| 규칙셋 | 설명 |
|--------|------|
| p/smart-contracts | Semgrep Registry 공식 |
| Decurity/semgrep-smart-contracts | DeFi 익스플로잇 기반 |
| compound-semgrep-rules | Compound V3 전용 |

#### 설치 및 사용
```bash
# 설치
pip install semgrep

# 사용
semgrep --config p/smart-contracts path/to/project
```

#### 평가 항목 매핑
- 커스텀 패턴으로 프로젝트별 취약점 탐지

#### 공식 링크
- Registry: https://semgrep.dev/p/smart-contracts
- Decurity Rules: https://github.com/Decurity/semgrep-smart-contracts

---

### 4.5 Echidna

#### 도구 소개
Echidna는 Trail of Bits에서 개발한 **속성 기반 퍼징** 도구입니다. Haskell로 작성되었습니다.

#### 주요 특징
- 사용자 정의 속성 테스트
- Slither 통합
- 소스 코드 커버리지 리포트

#### 설치 및 사용
```bash
# Docker
docker pull trailofbits/eth-security-toolbox

# 사용
echidna-test contract.sol --contract ContractName
```

#### 공식 링크
- GitHub: https://github.com/crytic/echidna
- 문서: https://secure-contracts.com/program-analysis/echidna/

---

### 4.6 Medusa

#### 도구 소개
Medusa는 Echidna의 후속 버전으로, **Go 기반 병렬 처리 퍼저**입니다. Geth 기반으로 구현되어 EVM 호환성이 뛰어납니다.

#### Echidna vs Medusa
| 특징 | Echidna | Medusa |
|------|---------|--------|
| 언어 | Haskell | Go |
| 병렬 처리 | 제한적 | 완전 지원 |
| 속도 | 중간 | 빠름 |

#### 설치 및 사용
```bash
# Homebrew
brew install medusa

# 사용
medusa init
medusa fuzz
```

#### 공식 링크
- GitHub: https://github.com/crytic/medusa
- 문서: https://secure-contracts.com/program-analysis/medusa/

---

### 4.7 Certora Prover

#### 도구 소개
Certora Prover는 **형식 검증(Formal Verification)** 도구로, 수학적 증명을 통해 코드 정확성을 보장합니다. 2025년 오픈소스로 공개되었습니다.

#### 주요 특징
- CVL (Certora Verification Language) 사용
- SMT Solver로 모든 가능한 경로 검증
- EVM, Solana, Stellar 지원

#### 가격
| 플랜 | 가격 | 특징 |
|------|------|------|
| Free | $0 | 월 2,000분 |
| Premium | 문의 | 무제한 |
| Enterprise | 문의 | 전담 지원 |

#### 설치 및 사용
```bash
pip install certora-cli

certoraRun contracts/ERC20.sol \
  --verify ERC20:certora/specs/ERC20.spec
```

#### 평가 항목 매핑
- **정형 검증 완료**: 수학적 보증 여부

#### 공식 링크
- 웹사이트: https://www.certora.com
- GitHub: https://github.com/Certora/CertoraProver
- 문서: https://docs.certora.com

---

### 4.8 SolidityScan

#### 서비스 소개
SolidityScan은 **클라우드 기반** 스마트 컨트랙트 취약점 스캐너입니다.

#### 주요 API
- QuickScan API: 빠른 스캔
- ThreatScore API: 위협 점수
- Vulnerability Score API: 취약점 점수

#### 가격
| 플랜 | 가격 |
|------|------|
| Trial | 무료 |
| On Demand | $29.99 |
| Individual | $199.99 |
| Pro | $499.99 |

#### 통합
- GitHub, GitLab, VS Code, Slack, Remix

#### 공식 링크
- 웹사이트: https://solidityscan.com
- API 문서: https://apidoc.solidityscan.com

---

### 4.9 ChainGPT Auditor

#### 서비스 소개
ChainGPT는 **AI 기반** 스마트 컨트랙트 감사 도구입니다. 30초 내 빠른 감사가 가능합니다.

#### 주요 기능
- Quick Audit: 30초 내 개요
- Full Audit: 2시간 내 심층 분석
- Multi-Chain 지원

#### 가격 (크레딧 기반)
- 1 CGPTc = $0.01
- 기본 요청: 1 CGPTc
- In-depth Audit: 1,000 CGPTc ($10)

#### 탐지 항목
- 보안 및 익스플로잇 방어
- 액세스 제어
- Gas 최적화
- 표준 준수성 (ERC-20/721)

#### 공식 링크
- 웹사이트: https://www.chaingpt.org/smart-contract-auditor
- API 문서: https://docs.chaingpt.org/dev-docs-b2b-saas-api-and-sdk/smart-contracts-auditor-api-and-sdk

---

### 4.10 Trail of Bits Skills (Claude Code 플러그인)

#### 서비스 소개
Trail of Bits Skills는 **Claude Code용 보안 분석 플러그인 마켓플레이스**입니다. AI 지원 보안 워크플로우를 제공합니다.

#### 주요 플러그인
| 플러그인 | 기능 |
|---------|------|
| building-secure-contracts | 6개 체인 취약점 스캐너 |
| entry-point-analyzer | 상태 변경 함수 식별 |
| spec-to-code-compliance | 사양-코드 준수 검사 |
| static-analysis | CodeQL, Semgrep, SARIF 파싱 |

#### 지원 체인/언어
- Algorand, Cairo, Cosmos, Solana, Substrate, TON
- Solidity, Vyper, Move, CosmWasm

#### 설치
```bash
/plugin marketplace add trailofbits/skills
/plugin install trailofbits/skills/plugins/building-secure-contracts
```

#### 평가 항목 매핑
- **Entry Point 분석**: Owner 권한, 업그레이드 가능성
- **취약점 스캔**: 체인별 취약점 패턴
- **Code Maturity**: 테스트, 인증, 표준 준수

#### 제약사항
- Claude Code 환경 필요
- 외부 도구(Slither, CodeQL) 선택적

#### 공식 링크
- GitHub: https://github.com/trailofbits/skills
- 라이선스: CC BY-SA 4.0

---

## 미지원 체인 예외 처리

### 데이터 제공자 우선순위

Etherscan이 지원하지 않는 체인의 경우 다음 순서로 fallback:

1. **Etherscan V2** → 60+ 체인 지원 여부 확인
2. **Blockscout** → 3,000+ 체인 (Etherscan 호환)
3. **Routescan** → 170+ 체인
4. **멀티체인 API** → GoldRush, Moralis, Chainbase
5. **RPC 직접** → 최후 수단

### 예외 처리 권장

```
소스 미검증/데이터 없음 → "unknown" 처리 + 점수 패널티
```

---

## 참고 자료

- 이 문서는 2026년 1월 기준으로 작성되었습니다.
- 각 서비스의 최신 정보는 공식 문서를 참조하세요.
- 가격 정보는 변경될 수 있습니다.
