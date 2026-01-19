# 디지털 자산 보안 평가 시스템 (Security Evaluation)

## 1. 프로젝트 개요

### 1.1 목적
디지털 자산(코인/토큰)의 **보안 리스크를 경고**하기 위한 평가 점수 산출 시스템.
투자 의사결정의 한 축으로서 "보안 측면에서 얼마나 신뢰할 수 있는가"를 수치화한다.

### 1.2 시스템 역할
이 프로젝트는 **데이터 파이프라인**에 집중한다:
1. **수집**: 외부 API/웹에서 보안 관련 데이터 수집
2. **정규화**: 체인/소스별 데이터를 통합 포맷으로 변환
3. **평가**: 점수 산출 및 리스크 플래그 판별
4. **적재**: Supabase에 평가 결과 저장 (시계열 포함)

> 대시보드/UI는 별도 프로젝트에서 담당

### 1.3 대상 자산
- **ERC-20 토큰** (Ethereum 및 EVM 호환 체인)
- **메인넷 토큰** (BTC, ETH, SOL 등)
- **멀티체인**: Ethereum, BSC, Polygon, Arbitrum, Solana, Bitcoin 등

---

## 2. 평가 프레임워크

### 2.1 체인별 평가 분리

체인 특성에 따라 평가 가능한 항목이 다르므로, 체인 유형별로 프레임워크를 분리한다.

| 체인 유형 | 대표 체인 | 평가 중점 |
|----------|----------|----------|
| **EVM** | Ethereum, BSC, Polygon, Arbitrum | 스마트컨트랙트 보안, 권한/중앙화, 토큰 안전성 |
| **UTXO** | Bitcoin, Litecoin | 네트워크 안정성, 운영 리스크, 거버넌스 |
| **SVM** | Solana | 프로그램 권한, 업그레이드 구조, 토큰 제한 |

### 2.2 평가 카테고리 (EVM 기준, 100점 만점)

> UTXO/SVM은 해당 항목 중 적용 가능한 것만 평가하고, 나머지는 "N/A" 처리 후 가중치 재분배

#### 2.2.1 코드 보안 (Code Security) - 45점

| 항목 | 설명 | 데이터 소스 | 배점 |
|------|------|------------|------|
| 소스코드 공개 | 컨트랙트 소스 검증/공개 여부 | Etherscan API | 5 |
| 감사 여부 | 외부 보안 감사 실행 여부 | CertiK, Web Search | 10 |
| 감사 업체 신뢰도 | 감사 업체 Tier (1/2/3) | DB + Web Search | 5 |
| 감사 범위/최신성 | 감사 커버리지 및 최신 여부 | Audit Report 분석 | 5 |
| 알려진 취약점 | 해킹 이력, CVE, 익스플로잇 | Rekt DB, Web Search | 8 |
| 코드 품질 | 표준 준수 (ERC-20/721), 패턴 | 소스코드 분석 | 3 |
| 개발 활동 | GitHub 커밋/이슈 활동 | GitHub API | 3 |
| 버그 바운티 | 버그 바운티 프로그램 운영 여부 | Immunefi, Web Search | 3 |
| 인시던트 대응 | 과거 보안 사고 대응 이력/품질 | Web Search, Rekt DB | 3 |

#### 2.2.2 권한 및 중앙화 (Permission & Centralization) - 30점

| 항목 | 설명 | 데이터 소스 | 배점 |
|------|------|------------|------|
| Owner 권한 범위 | 관리자 권한 함수 존재/범위 | 소스코드 분석 | 8 |
| 업그레이드 가능성 | Proxy 패턴, 업그레이드 권한 | Etherscan API | 6 |
| 멀티시그 보호 | 관리 권한의 멀티시그 여부 | Gnosis Safe API, Web Search | 6 |
| 소유권 포기 | Renounce ownership 여부 | 트랜잭션 분석 | 4 |
| 민트/번 권한 | 추가 발행/소각 권한 존재 | 소스코드 분석, GoPlus | 6 |

#### 2.2.3 토큰 안전성 (Token Safety) - 25점

| 항목 | 설명 | 데이터 소스 | 배점 |
|------|------|------------|------|
| 허니팟 여부 | 매도 불가능 토큰 | GoPlus API | 8 |
| 숨겨진 거래세 | buy_tax, sell_tax | GoPlus API | 4 |
| 블랙리스트 기능 | 주소 블랙리스트 존재 | GoPlus, 소스 분석 | 3 |
| 화이트리스트 제한 | 거래 화이트리스트 | 소스 분석 | 3 |
| 전송 일시정지 | Pausable 기능 | GoPlus, 소스 분석 | 3 |
| 숨겨진 민트 | 숨겨진 발행 함수 | GoPlus API | 4 |

### 2.3 점수 체계

#### 등급 매핑

| 등급 | 점수 범위 | 의미 |
|------|----------|------|
| A+ | 90-100 | 매우 안전, 주요 리스크 없음 |
| A | 80-89 | 안전, 경미한 주의 사항 |
| B+ | 70-79 | 양호, 일부 리스크 존재 |
| B | 60-69 | 보통, 리스크 인지 필요 |
| C | 50-59 | 주의, 복수 리스크 존재 |
| D | 30-49 | 위험, 심각한 리스크 |
| F | 0-29 | 매우 위험, 치명적 리스크 |

#### 치명적 리스크 플래그 (Critical Risk Flags)

다음 항목 발견 시 **자동 F등급** 또는 **강제 하향**:

| 플래그 | 조건 | 처리 |
|--------|------|------|
| `HONEYPOT` | 허니팟 확인됨 | 자동 F |
| `HACKED_UNRESOLVED` | 해킹 이력 있음 (미해결) | 자동 F |
| `HIDDEN_MINT` | 숨겨진 민트 함수 존재 | 자동 F |
| `RUGPULL_HISTORY` | 러그풀 이력 | 자동 F |
| `HIGH_TAX` | 거래세 > 10% | D 이하로 제한 |
| `NO_SOURCE` | 소스코드 미공개 | C 이하로 제한 |

#### 의심 리스크 (Warning Flags)

| 플래그 | 조건 | 처리 |
|--------|------|------|
| `PROXY_UPGRADEABLE` | 업그레이드 가능 컨트랙트 | -5점 |
| `CENTRALIZED_OWNER` | 단일 Owner, 멀티시그 없음 | -5점 |
| `LOW_AUDIT_COVERAGE` | 감사 커버리지 < 50% | -3점 |
| `STALE_AUDIT` | 감사 후 6개월+ 코드 변경 | -3점 |

---

## 3. 외부 보안사 기준 비교

### 3.1 CertiK Skynet

**6대 카테고리** (참고: https://skynet.certik.com/skynet-score-methodology)

| 카테고리 | 세부 항목 |
|----------|----------|
| Code Security | Audit History, Audit Analysis, Audit Coverage, Audit Freshness, Token Scan, GitHub Monitoring |
| Fundamental Health | Quality Assessment, Team Identity/Verification, Funding Profile |
| Operational Resilience | Website Scan, Bug Bounty, Incidents History, Project Maturity |
| Governance Strength | Centralization Risk, Holder Distribution, Token Activity |
| Market Dynamic | Market Cap, Trading Volume, CEX Holding |
| Community Trust | Social Audience, Activity, Sentiment, Engagement |

### 3.2 Hacken

**스마트컨트랙트 감사 심각도 공식**:
```
Severity = sqrt(0.5 * Likelihood + 0.5 * Impact - 0.2 * Complexity) / (1 + 0.25 * Exploitability)
```

**14개 취약점 카테고리**: Access Control, Reentrancy, Arithmetic Errors, Initialization/Upgradeability, Business Logic, Economic Attacks, DoS, Asset Safety, Front-Running/MEV, Randomness, Time Manipulation, External Interaction, Chain-Specific, Gas Optimization

**등급 체계**: AAA(90-100) ~ E(0)

### 3.3 PeckShield

**OWASP 기반 리스크 산정**:
```
Risk = Likelihood x Impact
```

**심각도 매트릭스**:
| Likelihood \ Impact | High | Medium | Low |
|---------------------|------|--------|-----|
| High | Critical | High | Medium |
| Medium | High | Medium | Low |
| Low | Medium | Low | Low |

**Rug/Honeypot 플래그**: 무제한 민트, 매도 제한, 블랙리스트, 허니팟, 거래 활동 이상

### 3.4 우리 프레임워크와 매핑

| 우리 카테고리 | CertiK | Hacken | PeckShield |
|--------------|--------|--------|------------|
| 코드 보안 | Code Security | 14개 취약점 카테고리 | Audit findings (CWE) |
| 권한/중앙화 | Governance Strength | Access Control, Upgradeability | Admin power flags |
| 토큰 안전성 | Token Scan | Economic Attacks | Rug/Honeypot indicators |

---

## 4. 데이터 파이프라인

### 4.1 수집 단계

```
[외부 API] → [Collector] → [raw_data 테이블]
```

| 데이터 소스 | 수집 대상 | 주기 |
|------------|----------|------|
| GoPlus API | 토큰 안전성 (허니팟, 세금, 민트) | 일 1회 |
| Etherscan API | 컨트랙트 소스, 트랜잭션 | 일 1회 |
| CoinGecko API | 토큰 메타데이터, 컨트랙트 주소 | 일 1회 |
| GitHub API | 커밋, 이슈, 기여자 활동 | 주 1회 |
| Web Search | 감사 이력, 해킹 뉴스, 팀 정보 | 주 1회 |
| Rekt DB | 해킹 이력 | 주 1회 |

### 4.2 정규화 단계

```
[raw_data] → [Normalizer] → [normalized_findings 테이블]
```

- 체인별 데이터 포맷 통합
- 중복 제거 및 데이터 품질 검증
- 결측 데이터 마킹 (`unknown`, `not_applicable`)

### 4.3 평가 단계

```
[normalized_findings] → [Evaluator] → [score_summary 테이블]
```

- 카테고리별 점수 계산
- 치명적/의심 리스크 플래그 판별
- 최종 등급 산출

### 4.4 적재 단계 (시계열)

```
[score_summary] → [Archiver] → [score_timeseries 테이블]
```

- 일/주/월 단위 스냅샷 저장
- 점수 변동 추적
- 리스크 플래그 변화 이력

---

## 5. 데이터 모델 (Supabase)

### 5.1 테이블 구조

```sql
-- 자산 마스터
CREATE TABLE assets (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  symbol VARCHAR(20) NOT NULL,
  name VARCHAR(100),
  chain VARCHAR(20) NOT NULL,
  contract_address VARCHAR(100),
  coingecko_id VARCHAR(100),
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW(),
  UNIQUE(chain, contract_address)
);

-- 수집 원본 데이터
CREATE TABLE raw_data (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  asset_id UUID REFERENCES assets(id),
  source VARCHAR(50) NOT NULL, -- 'goplus', 'etherscan', 'github', etc.
  data_type VARCHAR(50) NOT NULL,
  raw_json JSONB NOT NULL,
  collected_at TIMESTAMPTZ DEFAULT NOW()
);

-- 정규화된 평가 항목
CREATE TABLE normalized_findings (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  asset_id UUID REFERENCES assets(id),
  category VARCHAR(50) NOT NULL, -- 'code_security', 'permission', 'token_safety'
  item VARCHAR(50) NOT NULL, -- 'honeypot', 'audit_exists', etc.
  value VARCHAR(100),
  confidence FLOAT, -- 0.0 ~ 1.0
  source VARCHAR(50),
  evidence_url TEXT,
  evaluated_at TIMESTAMPTZ DEFAULT NOW()
);

-- 평가 결과 요약
CREATE TABLE score_summary (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  asset_id UUID REFERENCES assets(id),
  total_score INT NOT NULL,
  grade CHAR(2) NOT NULL, -- 'A+', 'A', 'B+', 'B', 'C', 'D', 'F'
  code_security_score INT,
  permission_score INT,
  token_safety_score INT,
  critical_flags TEXT[], -- ['HONEYPOT', 'HIDDEN_MINT']
  warning_flags TEXT[],
  evaluated_at TIMESTAMPTZ DEFAULT NOW()
);

-- 시계열 평가 스냅샷
CREATE TABLE score_timeseries (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  asset_id UUID REFERENCES assets(id),
  period_type VARCHAR(10) NOT NULL, -- 'daily', 'weekly', 'monthly'
  period_start DATE NOT NULL,
  total_score INT NOT NULL,
  grade CHAR(2) NOT NULL,
  code_security_score INT,
  permission_score INT,
  token_safety_score INT,
  critical_flags TEXT[],
  warning_flags TEXT[],
  created_at TIMESTAMPTZ DEFAULT NOW(),
  UNIQUE(asset_id, period_type, period_start)
);

-- 근거 링크/증거
CREATE TABLE evidence (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  finding_id UUID REFERENCES normalized_findings(id),
  evidence_type VARCHAR(50), -- 'url', 'screenshot', 'api_response'
  content TEXT,
  created_at TIMESTAMPTZ DEFAULT NOW()
);
```

### 5.2 인덱스

```sql
CREATE INDEX idx_raw_data_asset ON raw_data(asset_id);
CREATE INDEX idx_raw_data_source ON raw_data(source);
CREATE INDEX idx_findings_asset ON normalized_findings(asset_id);
CREATE INDEX idx_findings_category ON normalized_findings(category);
CREATE INDEX idx_score_asset ON score_summary(asset_id);
CREATE INDEX idx_timeseries_asset_period ON score_timeseries(asset_id, period_type, period_start);
```

---

## 6. 기술 스택

### 6.1 Backend (Python FastAPI)

```
security-evaluation/
├── backend/
│   ├── main.py
│   ├── app/
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   └── scheduler.py        # 수집/평가 스케줄러
│   │   ├── collectors/
│   │   │   ├── goplus.py
│   │   │   ├── etherscan.py
│   │   │   ├── coingecko.py
│   │   │   ├── github.py
│   │   │   └── web_search.py
│   │   ├── normalizers/
│   │   │   ├── evm_normalizer.py
│   │   │   ├── utxo_normalizer.py
│   │   │   └── svm_normalizer.py
│   │   ├── evaluators/
│   │   │   ├── score_calculator.py
│   │   │   ├── flag_detector.py
│   │   │   └── grade_mapper.py
│   │   ├── archivers/
│   │   │   └── timeseries_archiver.py
│   │   ├── models/
│   │   │   ├── asset.py
│   │   │   ├── finding.py
│   │   │   ├── score.py
│   │   │   └── enums.py
│   │   └── db/
│   │       └── supabase.py
│   └── requirements.txt
```

### 6.2 환경 변수 (.env)

```env
# Supabase
SUPABASE_URL=
SUPABASE_KEY=

# 필수 API
ETHERSCAN_API_KEY=
GOPLUS_BASE_URL=https://api.gopluslabs.io
COINGECKO_API_KEY=

# 선택 API
CERTIK_API_KEY=
GITHUB_TOKEN=
ANTHROPIC_API_KEY=  # 웹검색용
```

---

## 7. 외부 서비스 연동

### 7.1 MVP 필수 (무료)

| 서비스 | 용도 | 비용 |
|--------|------|------|
| GoPlus Security | 토큰 안전성 (허니팟, 세금, 민트) | Free |
| Etherscan V2 | 컨트랙트 소스, 트랜잭션 | Free tier |
| CoinGecko | 토큰 메타데이터 | Free tier |

### 7.2 확장 단계 (유료/선택)

| 서비스 | 용도 | 비용 |
|--------|------|------|
| CertiK Skynet API | 감사 정보, 보안 점수 | 유료 (문의) |
| GitHub API | 개발 활동 분석 | Free |
| DeFiLlama | TVL, 해킹 DB | Free ~ $300/월 |

### 7.3 데이터 보강 (Web Search)

| 항목 | 검색 키워드 |
|------|------------|
| 감사 이력 | "{project_name} audit report" |
| 해킹 이력 | "{project_name} hack exploit rekt" |
| 팀 정보 | "{project_name} team founders doxxed KYC" |
| 버그 바운티 | "{project_name} bug bounty immunefi" |

---

## 8. 개발 로드맵

### Phase 1: MVP - 기본 파이프라인 (1주)

**목표**: EVM 토큰 1개를 평가하여 Supabase에 저장할 수 있는 최소 기능

| 태스크 | 상세 | 산출물 |
|--------|------|--------|
| 1.1 프로젝트 구조 셋업 | Python 프로젝트, 의존성, 디렉토리 구조 | `backend/` 폴더, `requirements.txt` |
| 1.2 Supabase 연결 | 테이블 생성, 연결 테스트 | `shared/supabase_schema.sql`, `app/db/supabase.py` |
| 1.3 GoPlus Collector | 토큰 안전성 API 연동 | `app/collectors/goplus.py` |
| 1.4 Etherscan Collector | 컨트랙트 소스/검증 여부 | `app/collectors/etherscan.py` |
| 1.5 EVM Normalizer | GoPlus/Etherscan 데이터 정규화 | `app/normalizers/evm_normalizer.py` |
| 1.6 Score Calculator | 3개 카테고리 점수 계산 | `app/evaluators/score_calculator.py` |
| 1.7 Flag Detector | 치명적/의심 리스크 플래그 판별 | `app/evaluators/flag_detector.py` |
| 1.8 Grade Mapper | 점수 → 등급 변환 | `app/evaluators/grade_mapper.py` |
| 1.9 통합 테스트 | 단일 토큰 평가 E2E | 테스트 스크립트, 샘플 결과 |

**검증**: USDT(Ethereum) 평가 → score_summary 테이블에 저장

---

### Phase 2: 정규화 및 저장 (1주)

**목표**: 복수 자산 처리, 시계열 저장, 스케줄러

| 태스크 | 상세 | 산출물 |
|--------|------|--------|
| 2.1 CoinGecko Collector | 자산 메타데이터 (symbol, name, contract) | `app/collectors/coingecko.py` |
| 2.2 Asset Manager | 자산 등록/조회/업데이트 | `app/services/asset_manager.py` |
| 2.3 Batch Evaluator | 복수 자산 일괄 평가 | `app/services/batch_evaluator.py` |
| 2.4 Timeseries Archiver | 일간 스냅샷 저장 | `app/archivers/timeseries_archiver.py` |
| 2.5 Scheduler | 일간 수집/평가 스케줄러 | `app/core/scheduler.py` |
| 2.6 에러 핸들링 | API 실패, 데이터 결측 처리 | 에러 핸들링 로직 |

**검증**: 상위 10개 ERC-20 토큰 일괄 평가, 일간 스냅샷 저장

---

### Phase 3: 확장 (1주)

**목표**: 추가 데이터 소스, 멀티체인, 주간/월간 저장

| 태스크 | 상세 | 산출물 |
|--------|------|--------|
| 3.1 GitHub Collector | 개발 활동 (커밋, 이슈) | `app/collectors/github.py` |
| 3.2 Web Search | 감사/해킹 이력 검색 | `app/collectors/web_search.py` |
| 3.3 Rekt DB Collector | 해킹 이력 | `app/collectors/rekt.py` |
| 3.4 Immunefi Collector | 버그 바운티 프로그램 | `app/collectors/immunefi.py` |
| 3.5 멀티체인 지원 | BSC, Polygon, Arbitrum | Collector 확장 |
| 3.6 주간/월간 Archiver | 주/월 단위 집계 | Archiver 확장 |

**검증**: GitHub 있는 프로젝트 평가, BSC 토큰 평가

---

### Phase 4: 고도화 (1주)

**목표**: 추가 체인, API 제공, 알림

| 태스크 | 상세 | 산출물 |
|--------|------|--------|
| 4.1 CertiK API (선택) | Skynet 점수/감사 정보 | `app/collectors/certik.py` |
| 4.2 Solana 지원 | SVM 체인 평가 | `app/normalizers/svm_normalizer.py` |
| 4.3 Bitcoin 지원 | UTXO 체인 평가 | `app/normalizers/utxo_normalizer.py` |
| 4.4 REST API | 평가 결과 조회 API | FastAPI 엔드포인트 |
| 4.5 점수 변동 알림 | 등급 변경 시 트리거 | Supabase Function 또는 Webhook |
| 4.6 문서화 | API 문서, 운영 가이드 | `docs/` |

**검증**: Solana 토큰 평가, API로 결과 조회

---

## 9. 즉시 시작 가능한 작업 (Phase 1 상세)

### 1.1 프로젝트 구조 셋업

```bash
# 디렉토리 생성
mkdir -p backend/app/{core,collectors,normalizers,evaluators,archivers,models,db}

# 파일 생성
touch backend/main.py
touch backend/app/__init__.py
touch backend/app/core/{__init__.py,config.py,scheduler.py}
touch backend/app/collectors/{__init__.py,goplus.py,etherscan.py,coingecko.py}
touch backend/app/normalizers/{__init__.py,evm_normalizer.py}
touch backend/app/evaluators/{__init__.py,score_calculator.py,flag_detector.py,grade_mapper.py}
touch backend/app/archivers/{__init__.py,timeseries_archiver.py}
touch backend/app/models/{__init__.py,asset.py,finding.py,score.py,enums.py}
touch backend/app/db/{__init__.py,supabase.py}
touch backend/requirements.txt

# 공유 스키마
mkdir -p shared
touch shared/supabase_schema.sql
```

### 1.2 requirements.txt

```
fastapi>=0.104.0
uvicorn>=0.24.0
httpx>=0.25.0
supabase>=2.0.0
pydantic>=2.0.0
pydantic-settings>=2.0.0
python-dotenv>=1.0.0
apscheduler>=3.10.0
```

### 1.3 우선순위 API 연동

1. **GoPlus** (무료, 즉시 사용 가능)
   - 엔드포인트: `https://api.gopluslabs.io/api/v1/token_security/{chain_id}?contract_addresses={address}`
   - 반환: 허니팟, 거래세, 민트, 블랙리스트 등

2. **Etherscan** (무료 tier)
   - 엔드포인트: `https://api.etherscan.io/v2/api?chainid=1&module=contract&action=getsourcecode&address={address}`
   - 반환: 소스코드 검증 여부, 컨트랙트 이름

### 1.4 첫 번째 마일스톤

**입력**: Ethereum USDT 컨트랙트 주소 (`0xdAC17F958D2ee523a2206206994597C13D831ec7`)

**출력**: 
```json
{
  "asset": "USDT",
  "chain": "ethereum",
  "total_score": 78,
  "grade": "B+",
  "code_security_score": 38,
  "permission_score": 22,
  "token_safety_score": 18,
  "critical_flags": [],
  "warning_flags": ["CENTRALIZED_OWNER"]
}
```

---

## 9. 참고 리소스

### 보안사 방법론
- CertiK Skynet: https://skynet.certik.com/skynet-score-methodology
- Hacken Docs: https://docs.hacken.io/methodologies/smart-contracts/
- PeckShield (OWASP): https://owasp.org/www-community/OWASP_Risk_Rating_Methodology

### 보안 API
- GoPlus Security: https://docs.gopluslabs.io/
- Etherscan V2: https://docs.etherscan.io/etherscan-v2
- Token Sniffer: https://tokensniffer.com/

### 해킹/감사 데이터베이스
- Rekt News: https://rekt.news/
- DeFiLlama Hacks: https://defillama.com/hacks
- Immunefi: https://immunefi.com/

### 정적 분석 도구
- Slither: https://github.com/crytic/slither
- Mythril: https://github.com/ConsenSys/mythril
