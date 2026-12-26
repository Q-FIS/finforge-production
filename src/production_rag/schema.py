"""Data contracts for Production RAG system. All types defined day 1."""

from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any
from datetime import datetime


# ============================================================================
# TEAM 1: RETRIEVAL OUTPUT
# ============================================================================

@dataclass
class Hit:
    """One retrieved passage from documents."""
    text: str
    page: int
    score: float  # 0.0-1.0
    source: str  # "text", "table", "consolidation"
    document: str  # "infosys_fy2025", "asian_paints_fy2025", etc.
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class RetrievalResult:
    """Output from TEAM 1 (Retrieval Wing)."""
    hits: List[Hit]
    retrieval_time_ms: float
    method: str  # "routing", "hybrid", "hyde"
    cache_hit: bool = False


# ============================================================================
# TEAM 2: GENERATION OUTPUT
# ============================================================================

@dataclass
class Claim:
    """One factual claim extracted from answer."""
    text: str
    type: str  # "numerical", "entity", "temporal", "relationship"
    verified: bool
    confidence: float  # 0.0-1.0
    citation: Optional[str] = None  # "C1", "C2", etc.


@dataclass
class GenerationResult:
    """Output from TEAM 2 (Generation Wing)."""
    answer: str
    claims: List[Claim]
    llm_time_ms: float
    model_used: str  # "claude-haiku", "mistral-7b"
    tokens_used: int


# ============================================================================
# TEAM 3: QUALITY OUTPUT
# ============================================================================

@dataclass
class VerificationResult:
    """Output from TEAM 3 (Quality Wing)."""
    hallucination_rate: float  # 0.0-1.0
    verified_claims: int
    unverified_claims: int
    confidence_score: float  # 0.0-1.0
    should_abstain: bool
    brier_score: float  # For calibration


# ============================================================================
# FINAL OUTPUT (Assembled by all 4 teams)
# ============================================================================

@dataclass
class FinalAnswer:
    """What the user receives."""
    status: str  # "answered", "not_found", "error", "abstained"
    answer: Optional[str]
    confidence: float  # 0.0-1.0
    citations: List[Dict[str, Any]]  # List of Hit objects with citations

    # Timestamps & metrics
    retrieval_time_ms: float
    generation_time_ms: float
    verification_time_ms: float
    total_time_ms: float

    # Audit trail (from TEAM 4)
    query_id: str
    timestamp: datetime
    tenant_id: Optional[str] = None
    model_used: str = "claude-haiku"
    tokens_used: int = 0
    cost_usd: float = 0.0

    # Trace (from Langfuse)
    trace_url: Optional[str] = None


# ============================================================================
# Knowledge Graph (Person 4)
# ============================================================================

@dataclass
class Entity:
    """Financial entity from documents."""
    name: str
    type: str  # "company", "metric", "time_period"
    aliases: List[str] = field(default_factory=list)
    documents: List[str] = field(default_factory=list)  # Which reports mention it


@dataclass
class Relationship:
    """Relationship between entities."""
    subject: str
    predicate: str  # "has_metric", "trends_upward", "compares_with"
    object: str
    value: Optional[float] = None


@dataclass
class FinancialKG:
    """Financial Knowledge Graph built from corpus."""
    entities: Dict[str, Entity]
    relationships: List[Relationship]
    built_at: datetime = field(default_factory=datetime.now)
