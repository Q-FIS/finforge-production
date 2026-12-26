"""Production RAG Pipeline Orchestration - Calls all 4 teams."""

import sys
import uuid
from datetime import datetime

# Import stubs (each team replaces these as they implement)
from production_rag.retrieval._stubs import multi_stage_retrieve, semantic_route
from production_rag.generation._stubs import generate_answer, extract_claims_from_answer
from production_rag.quality._stubs import build_verification_result, compute_confidence_score
from production_rag.infrastructure._stubs import trace_query, log_metrics, track_costs

from production_rag.schema import FinalAnswer


def run_pipeline(question: str, tenant_id: str = None) -> FinalAnswer:
    """Execute full Production RAG pipeline.

    Day 1: All teams return stub data, pipeline is green.
    Week 1-3: Each team replaces their stubs with real implementations.

    Args:
        question: User's query
        tenant_id: Optional tenant ID for multi-tenancy

    Returns:
        FinalAnswer with status, answer, confidence, citations, metrics
    """
    query_id = str(uuid.uuid4())
    start_time = datetime.now()

    try:
        # TEAM 1: Retrieval
        route_type = semantic_route(question)
        retrieval_result = multi_stage_retrieve(question, route_type, k=10)

        # TEAM 2: Generation
        answer_model = "7b" if route_type == "simple" else "haiku"
        context = [hit.text for hit in retrieval_result.hits]
        generation_result = generate_answer(question, context, model=answer_model)
        claims = extract_claims_from_answer(generation_result.answer)

        # TEAM 3: Quality
        verification_result = build_verification_result(
            claims,
            hallucination_rate=0.0
        )
        confidence = compute_confidence_score(
            retrieval_quality=0.9,
            citation_precision=0.9,
            verification_score=0.9,
            multi_source_agreement=0.9
        )

        # TEAM 4: Infrastructure
        total_time_ms = (datetime.now() - start_time).total_seconds() * 1000
        cost = track_costs(answer_model, generation_result.tokens_used)
        trace_url = trace_query(query_id, "complete", {
            "retrieval_time": retrieval_result.retrieval_time_ms,
            "generation_time": generation_result.llm_time_ms,
            "total_time": total_time_ms,
            "cost": cost
        })

        log_metrics("accuracy", 0.82)
        log_metrics("latency_ms", total_time_ms)
        log_metrics("hallucination_rate", verification_result.hallucination_rate)

        # Build final answer
        return FinalAnswer(
            status="answered",
            answer=generation_result.answer,
            confidence=confidence,
            citations=[{"text": hit.text, "page": hit.page, "document": hit.document}
                      for hit in retrieval_result.hits],
            retrieval_time_ms=retrieval_result.retrieval_time_ms,
            generation_time_ms=generation_result.llm_time_ms,
            verification_time_ms=0.0,  # TODO: Person 7-8 to measure
            total_time_ms=total_time_ms,
            query_id=query_id,
            timestamp=start_time,
            tenant_id=tenant_id,
            model_used=answer_model,
            tokens_used=generation_result.tokens_used,
            cost_usd=cost,
            trace_url=trace_url
        )

    except Exception as e:
        print(f"Error in pipeline: {e}", file=sys.stderr)
        return FinalAnswer(
            status="error",
            answer=None,
            confidence=0.0,
            citations=[],
            retrieval_time_ms=0.0,
            generation_time_ms=0.0,
            verification_time_ms=0.0,
            total_time_ms=0.0,
            query_id=query_id,
            timestamp=start_time,
            tenant_id=tenant_id,
            model_used="error",
            tokens_used=0,
            cost_usd=0.0
        )


if __name__ == "__main__":
    # Smoke test
    result = run_pipeline("What was Infosys profit in FY2025?")
    print(f"Query ID: {result.query_id}")
    print(f"Status: {result.status}")
    print(f"Answer: {result.answer}")
    print(f"Confidence: {result.confidence:.2f}")
    print(f"Latency: {result.total_time_ms:.1f}ms")
    print(f"Cost: ${result.cost_usd:.4f}")
