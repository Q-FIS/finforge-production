"""TEAM 3 Stubs - Quality functions. Person 7-8 replace STUB(...) markers."""

from production_rag.schema import VerificationResult, Claim
from typing import List, Dict, Any


# ==============================================================================
# PERSON 7: Fact Verification & Numerical Validation
# ==============================================================================

def verify_claim(claim: Claim, hit_text: str) -> bool:
    """STUB(QUAL-01): Verify if a claim is supported by the passage.

    Args:
        claim: Claim to verify
        hit_text: Passage text

    Returns:
        True if verified, False otherwise
    """
    # STUB: All claims verified
    return True


def verify_numerical_claim(claim_value: float, context_values: List[float]) -> bool:
    """STUB(QUAL-01): Verify numerical claims by checking against context.

    Args:
        claim_value: Claimed number
        context_values: Numbers from retrieved passages

    Returns:
        True if numerical claim is verified
    """
    # STUB: Verified
    if context_values and claim_value in context_values:
        return True
    return len(context_values) > 0  # Stub: verified if context exists


def detect_hallucination(answer: str, contexts: List[str]) -> Dict[str, Any]:
    """STUB(QUAL-02): Detect hallucinated content not in contexts.

    Args:
        answer: Generated answer
        contexts: Retrieved passages

    Returns:
        Dict with hallucination_rate and suspect_phrases
    """
    # STUB: 0% hallucination
    return {
        "hallucination_rate": 0.0,
        "suspect_phrases": []
    }


def build_verification_result(claims: List[Claim], hallucination_rate: float) -> VerificationResult:
    """STUB(QUAL-02): Build verification result from verified claims.

    Args:
        claims: List of Claim objects to verify
        hallucination_rate: Detected hallucination rate

    Returns:
        VerificationResult
    """
    # STUB: All claims verified
    verified = len([c for c in claims if c.verified])
    return VerificationResult(
        hallucination_rate=hallucination_rate,
        verified_claims=verified,
        unverified_claims=len(claims) - verified,
        confidence_score=0.9,
        should_abstain=False,
        brier_score=0.05
    )


# ==============================================================================
# PERSON 8: Confidence Calibration & Query Reformulation
# ==============================================================================

def compute_confidence_score(
    retrieval_quality: float,
    citation_precision: float,
    verification_score: float,
    multi_source_agreement: float
) -> float:
    """STUB(QUAL-03): Compute calibrated confidence score (0.0-1.0).

    Args:
        retrieval_quality: BM25/dense/hybrid quality (0.0-1.0)
        citation_precision: How precise the citations are (0.0-1.0)
        verification_score: Fact verification score (0.0-1.0)
        multi_source_agreement: Do multiple sources agree? (0.0-1.0)

    Returns:
        Calibrated confidence 0.0-1.0
    """
    # STUB: Average of signals
    return (retrieval_quality + citation_precision + verification_score + multi_source_agreement) / 4


def should_abstain(confidence: float, threshold: float = 0.5) -> bool:
    """STUB(QUAL-03): Decide whether to abstain (say "I don't know").

    Args:
        confidence: Computed confidence score
        threshold: Abstention threshold (default 0.5)

    Returns:
        True if should abstain
    """
    # STUB: Don't abstain unless very low confidence
    return confidence < threshold


def compute_brier_score(predicted_confidence: float, actual_correctness: bool) -> float:
    """STUB(QUAL-03): Compute Brier score for calibration measurement.

    Args:
        predicted_confidence: Model's predicted confidence
        actual_correctness: Was the answer actually correct?

    Returns:
        Brier score (0.0-1.0, lower is better)
    """
    # STUB: Good calibration
    actual = 1.0 if actual_correctness else 0.0
    return (predicted_confidence - actual) ** 2


def classify_intent(question: str) -> str:
    """STUB(QUAL-04): Classify question intent.

    Args:
        question: User's query

    Returns:
        "simple_lookup", "comparison", "numerical", "trend", "other"
    """
    # STUB: Simple lookup
    return "simple_lookup"


def reformulate_query(question: str, intent: str) -> str:
    """STUB(QUAL-04): Reformulate query for better retrieval.

    Args:
        question: Original user query
        intent: Classified intent

    Returns:
        Reformulated query string
    """
    # STUB: Return query unchanged
    return question


def disambiguate_question(question: str) -> Dict[str, Any]:
    """STUB(QUAL-04): Identify ambiguity and suggest clarifications.

    Args:
        question: User's query

    Returns:
        Dict with is_ambiguous, suggestions (list of clarifications)
    """
    # STUB: Not ambiguous
    return {
        "is_ambiguous": False,
        "suggestions": []
    }
