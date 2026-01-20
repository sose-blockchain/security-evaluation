-- Security Evaluation Database Schema
-- Supabase PostgreSQL

-- 자산 마스터
CREATE TABLE IF NOT EXISTS assets (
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
CREATE TABLE IF NOT EXISTS raw_data (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  asset_id UUID REFERENCES assets(id) ON DELETE CASCADE,
  source VARCHAR(50) NOT NULL, -- 'goplus', 'etherscan', 'github', etc.
  data_type VARCHAR(50) NOT NULL,
  raw_json JSONB NOT NULL,
  collected_at TIMESTAMPTZ DEFAULT NOW()
);

-- 정규화된 평가 항목
CREATE TABLE IF NOT EXISTS normalized_findings (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  asset_id UUID REFERENCES assets(id) ON DELETE CASCADE,
  category VARCHAR(50) NOT NULL, -- 'code_security', 'permission', 'token_safety'
  item VARCHAR(50) NOT NULL, -- 'honeypot', 'audit_exists', etc.
  value VARCHAR(100),
  confidence FLOAT, -- 0.0 ~ 1.0
  source VARCHAR(50),
  evidence_url TEXT,
  evaluated_at TIMESTAMPTZ DEFAULT NOW()
);

-- 평가 결과 요약
CREATE TABLE IF NOT EXISTS score_summary (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  asset_id UUID REFERENCES assets(id) ON DELETE CASCADE,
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
CREATE TABLE IF NOT EXISTS score_timeseries (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  asset_id UUID REFERENCES assets(id) ON DELETE CASCADE,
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
CREATE TABLE IF NOT EXISTS evidence (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  finding_id UUID REFERENCES normalized_findings(id) ON DELETE CASCADE,
  evidence_type VARCHAR(50), -- 'url', 'screenshot', 'api_response'
  content TEXT,
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- 인덱스
CREATE INDEX IF NOT EXISTS idx_raw_data_asset ON raw_data(asset_id);
CREATE INDEX IF NOT EXISTS idx_raw_data_source ON raw_data(source);
CREATE INDEX IF NOT EXISTS idx_raw_data_collected ON raw_data(collected_at);
CREATE INDEX IF NOT EXISTS idx_findings_asset ON normalized_findings(asset_id);
CREATE INDEX IF NOT EXISTS idx_findings_category ON normalized_findings(category);
CREATE INDEX IF NOT EXISTS idx_score_asset ON score_summary(asset_id);
CREATE INDEX IF NOT EXISTS idx_score_evaluated ON score_summary(evaluated_at);
CREATE INDEX IF NOT EXISTS idx_timeseries_asset_period ON score_timeseries(asset_id, period_type, period_start);

-- Updated at trigger
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

CREATE TRIGGER update_assets_updated_at
    BEFORE UPDATE ON assets
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();
