"""TEAM 2 Stubs - Generation functions. Person 4-6 replace STUB(...) markers."""

from production_rag.schema import GenerationResult, Claim, FinancialKG, Entity, Relationship
from datetime import datetime
from typing import List, Dict, Any


# ==============================================================================
# PERSON 4: Numerical Reasoning & Knowledge Graph
# ==============================================================================

def extract_numbers(hit_text: str) -> Dict[str, Any]:
    """STUB(GEN-01): Extract numerical values from text.

    Args:
        hit_text: Passage text

    Returns:
        Dict with extracted numbers, units, context
    """
    # STUB: Empty dict
    return {}


def calculate_aggregation(numbers: List[float], operation: str = "sum") -> float:
    """STUB(GEN-01): Aggregate numbers (sum, avg, min, max, yoy_change).

    Args:
        numbers: List of numeric values
        operation: "sum", "avg", "min", "max", "yoy_change"

    Returns:
        Result of aggregation
    """
    # STUB: Return first number
    if numbers:
        return numbers[0]
    return 0.0


def build_financial_kg(documents: List[str]) -> FinancialKG:
    """STUB(GEN-02): Build Financial Knowledge Graph from documents.

    Args:
        documents: List of document texts

    Returns:
        FinancialKG with entities and relationships
    """
    # STUB: Empty KG
    return FinancialKG(
        entities={},
        relationships=[],
        built_at=datetime.now()
    )


def link_entities(text: str, kg: FinancialKG) -> List[str]:
    """STUB(GEN-02): Entity linking - map text mentions to KG entities.

    Args:
        text: Passage text
        kg: Financial Knowledge Graph

    Returns:
        List of linked entity names
    """
    # STUB: Empty list
    return []


# ==============================================================================
# PERSON 5: Contradiction Detection & Ambiguity Resolution
# ==============================================================================

def detect_contradiction(claim1: str, claim2: str) -> bool:
    """STUB(GEN-03): Detect if two claims contradict each other.

    Args:
        claim1: First claim
        claim2: Second claim

    Returns:
        True if contradictory, False otherwise
    """
    # STUB: No contradictions detected
    return False


def check_consistency_across_sources(claims: List[str]) -> Dict[str, Any]:
    """STUB(GEN-03): Check consistency of claims across multiple sources.

    Args:
        claims: List of claims from different sources

    Returns:
        Dict with consistency score and conflicts found
    """
    # STUB: All consistent
    return {
        "consistency_score": 1.0,
        "conflicts": []
    }


def disambiguate_query(question: str) -> str:
    """STUB(GEN-04): Identify ambiguous terms and ask for clarification.

    Args:
        question: User's query

    Returns:
        Clarification question or empty string if unambiguous
    """
    # STUB: No ambiguity detected
    return ""


# ==============================================================================
# PERSON 6: Fine-Tuned Financial LLM (RAFT) & Routing
# ==============================================================================

def route_query(question: str) -> str:
    """STUB(GEN-05): Route query to 7B (simple) or Claude Haiku (complex).

    Args:
        question: User's query

    Returns:
        "7b" or "haiku"
    """
    # STUB: Route to Claude Haiku
    return "haiku"


def generate_answer(question: str, context: List[str], model: str = "haiku") -> GenerationResult:
    """STUB(GEN-05): Generate answer from context using selected model.

    Args:
        question: User's query
        context: List of retrieved passages
        model: "7b" or "haiku"

    Returns:
        GenerationResult with answer and claims
    """
    # STUB: Simple answer
    return GenerationResult(
        answer="STUB: This is a placeholder answer from " + model,
        claims=[
            Claim(
                text="STUB claim",
                type="numerical",
                verified=False,
                confidence=0.5
            )
        ],
        llm_time_ms=200.0,
        model_used=model,
        tokens_used=100
    )


def extract_claims_from_answer(answer: str) -> List[Claim]:
    """STUB(GEN-06): Extract factual claims from generated answer.

    Args:
        answer: Generated answer text

    Returns:
        List of Claim objects
    """
    # STUB: One generic claim
    return [
        Claim(
            text=answer[:50],  # First 50 chars as claim
            type="entity",
            verified=False,
            confidence=0.5
        )
    ]


def fine_tune_7b() -> Dict[str, Any]:
    """STUB(GEN-06): Fine-tune 7B LLM on financial Q&A examples (long operation).

    Returns:
        Dict with training metrics
    """
    # STUB: Pretend training happened
    return {
        "model": "mistral-7b-financed",
        "accuracy": 0.78,
        "training_time_hours": 2.5,
        "examples_used": 5000
    }
