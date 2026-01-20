from enum import Enum


class ChainType(str, Enum):
    EVM = "evm"
    UTXO = "utxo"
    SVM = "svm"


class Chain(str, Enum):
    ETHEREUM = "ethereum"
    BSC = "bsc"
    POLYGON = "polygon"
    ARBITRUM = "arbitrum"
    OPTIMISM = "optimism"
    AVALANCHE = "avalanche"
    BASE = "base"
    # UTXO
    BITCOIN = "bitcoin"
    LITECOIN = "litecoin"
    # SVM
    SOLANA = "solana"


# Chain ID mapping for EVM chains
CHAIN_IDS = {
    Chain.ETHEREUM: 1,
    Chain.BSC: 56,
    Chain.POLYGON: 137,
    Chain.ARBITRUM: 42161,
    Chain.OPTIMISM: 10,
    Chain.AVALANCHE: 43114,
    Chain.BASE: 8453,
}


class Category(str, Enum):
    CODE_SECURITY = "code_security"
    PERMISSION = "permission"
    TOKEN_SAFETY = "token_safety"


class Grade(str, Enum):
    A_PLUS = "A+"
    A = "A"
    B_PLUS = "B+"
    B = "B"
    C = "C"
    D = "D"
    F = "F"


class CriticalFlag(str, Enum):
    HONEYPOT = "HONEYPOT"
    HACKED_UNRESOLVED = "HACKED_UNRESOLVED"
    HIDDEN_MINT = "HIDDEN_MINT"
    RUGPULL_HISTORY = "RUGPULL_HISTORY"
    HIGH_TAX = "HIGH_TAX"
    NO_SOURCE = "NO_SOURCE"


class WarningFlag(str, Enum):
    PROXY_UPGRADEABLE = "PROXY_UPGRADEABLE"
    CENTRALIZED_OWNER = "CENTRALIZED_OWNER"
    LOW_AUDIT_COVERAGE = "LOW_AUDIT_COVERAGE"
    STALE_AUDIT = "STALE_AUDIT"
