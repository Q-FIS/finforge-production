"""TEAM 1 Stubs - All functions return valid fake data day 1. Person 1-3 replace STUB(...) markers."""

from production_rag.schema import Hit, RetrievalResult


# ==============================================================================
# PERSON 1: Advanced Retrieval & Multi-Modal Tables
# ==============================================================================

def semantic_route(question: str) -> str:
    """STUB(RET-01): Classify question as simple or complex.

    Args:
        question: User's query

    Returns:
        "simple" or "complex"
    """
    # STUB: Hard-coded for now
    return "simple"


def multi_stage_retrieve(question: str, route_type: str, k: int = 10) -> RetrievalResult:
    """STUB(RET-01): Multi-stage retrieval funnel (BM25 -> dense -> hybrid -> reranker).

    Args:
        question: User's query
        route_type: "simple" or "complex"
        k: Number of results to return

    Returns:
        RetrievalResult with top-k hits
    """
    # STUB: Return fake hits
    return RetrievalResult(
        hits=[
            Hit(
                text="STUB answer text from document",
                page=1,
                score=0.95,
                source="text",
                document="infosys_fy2025"
            ),
            Hit(
                text="STUB second result",
                page=2,
                score=0.87,
                source="text",
                document="infosys_fy2025"
            ),
        ],
        retrieval_time_ms=100.0,
        method="routing",
        cache_hit=False
    )


def extract_from_tables(pdf_path: str, page_num: int = None) -> list:
    """STUB(RET-02): Extract tables from PDF (Person 1 also owns multi-modal).

    Args:
        pdf_path: Path to PDF document
        page_num: Optional specific page

    Returns:
        List of extracted tables (each is a dict with rows, columns, headers)
    """
    # STUB: No tables found
    return []


def search_in_tables(question: str, tables: list) -> RetrievalResult:
    """STUB(RET-02): Search extracted tables for answers.

    Args:
        question: User's query
        tables: List of extracted tables

    Returns:
        RetrievalResult with hits from tables
    """
    # STUB: Empty result
    return RetrievalResult(
        hits=[],
        retrieval_time_ms=0.0,
        method="tables",
        cache_hit=False
    )


# ==============================================================================
# PERSON 2: Cross-Encoder Reranking & Domain Fine-tuning
# ==============================================================================

def cross_encode_rerank(question: str, hits: list, k: int = 10) -> list:
    """STUB(RET-03): Rerank hits using cross-encoder.

    Args:
        question: User's query
        hits: List of Hit objects from earlier stages
        k: Number to return

    Returns:
        Reranked list of top-k Hit objects
    """
    # STUB: Return first k hits unchanged
    return hits[:k]


def compute_rerank_score(question: str, hit_text: str) -> float:
    """STUB(RET-04): Compute cross-encoder score for question-passage pair.

    Args:
        question: User's query
        hit_text: Passage text

    Returns:
        Score 0.0-1.0
    """
    # STUB: Random score
    return 0.75


# ==============================================================================
# PERSON 3: HyDE & Query Expansion
# ==============================================================================

def generate_hypothetical_docs(question: str, num_docs: int = 3) -> list:
    """STUB(RET-05): Generate hypothetical documents for the question (HyDE).

    Args:
        question: User's query
        num_docs: Number of hypothetical docs to generate

    Returns:
        List of hypothetical document strings
    """
    # STUB: Return fake hypothetical docs
    return [
        f"Hypothetical doc 1 about: {question}",
        f"Hypothetical doc 2 about: {question}",
    ]


def expand_query(question: str) -> list:
    """STUB(RET-06): Expand query with synonyms and related terms.

    Args:
        question: User's query (e.g., "cash flow")

    Returns:
        List of expanded query terms (e.g., ["OCF", "operating cash flow"])
    """
    # STUB: No expansion
    return [question]


def retrieve_with_hyde(question: str, k: int = 10) -> RetrievalResult:
    """STUB(RET-05): Retrieve using HyDE (hypothetical embeddings).

    Args:
        question: User's query
        k: Number of results

    Returns:
        RetrievalResult from HyDE-enhanced retrieval
    """
    # STUB: Call multi-stage as fallback
    return multi_stage_retrieve(question, "simple", k)
