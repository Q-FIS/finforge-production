# Production RAG: 22 Issues for 12 People

Each issue is a 3-week mission. Use this template to create GitHub issues.

---

## TEAM 1: RETRIEVAL WING (3 people, 6 issues)

### RET-01: Person 1 - Advanced Retrieval & Multi-Modal Tables (Lead)
**Size:** M (3-5 days) | **Due:** Day 7

**What you build:**
- Multi-stage retrieval funnel: BM25 (top-1000) → Dense (top-100) → Hybrid RRF (top-50) → Reranker (top-10)
- Semantic query routing: simple questions use BM25 only (<100ms), complex use all stages (300ms)
- Table extraction from PDFs: extract financial tables, detect headers/rows/columns
- Query caching with Redis: target >50% cache hit rate

**Where:** `src/production_rag/retrieval/routing.py` and `tables.py`

**Get/Give:**
- Input: `question: str, company: str, year: int, route_type: str`
- Output: `RetrievalResult(hits: List[Hit], retrieval_time_ms: float, method: str, cache_hit: bool)`
- Example: "What was Infosys profit?" → 10 hits in 85ms

**Deliverable:**
- Recall@10 >90% on benchmark
- Simple <100ms, complex <300ms
- Table extraction >95% accurate
- Cache hit rate >50%

**Learn First:**
- Multi-stage retrieval (why BM25 + dense?)
- Reciprocal Rank Fusion (RRF)
- Query routing strategies
- Table extraction with PyMuPDF

**Tests:** `tests/retrieval/test_routing.py`

---

### RET-02: Person 1 - Multi-Modal Table Retrieval
**Size:** M (3-5 days) | **Due:** Day 10

**What you build:**
- Complete table extraction pipeline
- Table search: "Show revenue breakdown" → search table headers + cells
- Structured hit ranking (tables score higher if exact matches)
- Table hits returned alongside text hits

**Get/Give:**
- Input: `pdf_path: str, search_query: str`
- Output: `List[Hit]` with `source="table"` and table metadata
- Example: "What was segment revenue?" → Hits from revenue tables

**Deliverable:**
- Extract from 6 PDFs
- >95% table detection
- Find answers in tables reliably

**Tests:** `tests/retrieval/test_tables.py`

---

### RET-03: Person 2 - Cross-Encoder Reranking
**Size:** M (3-5 days) | **Due:** Day 7

**What you build:**
- Download fine-tuned cross-encoder (mmarco-MiniLM)
- Rerank top-100 from dense retrieval
- Output top-10 final results
- Measure ranking quality (NDCG@10, MRR)

**Get/Give:**
- Input: `question: str, hits: List[Hit], k: int=10`
- Output: `List[Hit]` reranked by cross-encoder score
- Example: Top-100 hits → reranked to top-10

**Deliverable:**
- NDCG@10 >0.8
- Reranking time <50ms per query
- Improves recall@10 by 5-10%

**Learn First:**
- Cross-encoder vs bi-encoder
- Fine-tuning cross-encoders on domain data
- Ranking metrics (NDCG, MRR)

**Tests:** `tests/retrieval/test_reranker.py`

---

### RET-04: Person 2 - Cross-Encoder Fine-Tuning
**Size:** M (3-5 days) | **Due:** Day 14

**What you build:**
- Fine-tune mmarco cross-encoder on financial domain
- Create training data: (question, finance_hit_positive, finance_hit_negative)
- Measure improvement: before/after fine-tuning
- Deploy fine-tuned model

**Get/Give:**
- Input: Training corpus, 100 benchmark questions
- Output: Fine-tuned model checkpoint, metrics report
- Example: 2.5 hour training on 5000 examples

**Deliverable:**
- Fine-tuned model deployed
- NDCG@10 improvement +5-15%
- Training reproducible (seed, hyperparams logged)

**Tests:** `tests/retrieval/test_finetune.py`

---

### RET-05: Person 3 - HyDE (Hypothetical Document Embeddings)
**Size:** M (3-5 days) | **Due:** Day 10

**What you build:**
- Generate hypothetical documents for each question (HyDE, ICLR 2023)
- Use LLM: "If {question} had a perfect answer, write it:" → generates hypothetical passage
- Embed hypothetical passages alongside real query embedding
- Retrieve using both, combine results with RRF

**Get/Give:**
- Input: `question: str, num_docs: int=3`
- Output: `List[str]` hypothetical documents
- Example: "cash flow" → generates 3 hypothetical docs about cash flow

**Deliverable:**
- Hypothetical generation working
- Retrieval recall improved by 5-8%
- Generation time <100ms per query

**Learn First:**
- HyDE paper (ICLR 2023)
- Hypothetical document generation
- When does HyDE help vs hurt?

**Tests:** `tests/retrieval/test_hyde.py`

---

### RET-06: Person 3 - Query Expansion & Synonym Matching
**Size:** M (3-5 days) | **Due:** Day 14

**What you build:**
- Expand queries with financial synonyms: "cash flow" → ["OCF", "operating cash flow", "cash generated"]
- Use domain glossary + embedding similarity
- Search with expanded queries, combine results with RRF
- Measure: does expansion help or hurt? (Track recall@10)

**Get/Give:**
- Input: `question: str`
- Output: `List[str]` expanded query terms
- Example: ["cash flow"] → ["cash flow", "OCF", "operating cash flow", ...]

**Deliverable:**
- Expansion glossary built
- Recall improvement +2-5%
- Expansion cost <50ms per query

**Tests:** `tests/retrieval/test_expansion.py`

---

## TEAM 2: GENERATION WING (4 people, 8 issues)

### GEN-01: Person 4 - Numerical Extraction & Aggregation
**Size:** M (3-5 days) | **Due:** Day 7

**What you build:**
- Extract numbers from passages: "profit ₹16,900 crore" → extract 16900, unit "crore", context "profit"
- Perform aggregations: sum/avg/min/max across years, YoY changes
- Validate extracted numbers (< 1 million? reasonable bounds?)
- Return structured numerical data

**Get/Give:**
- Input: `hit_text: str`
- Output: `Dict` with numbers, units, context, verification status
- Example: "Capex FY24: ₹5000cr, FY25: ₹6000cr" → {capex: [5000, 6000], units: "cr", yoy_change: +20%}

**Deliverable:**
- Extract from all 6 PDFs
- 100% numerical accuracy (manual check on 50 numbers)
- Aggregations working (sum, avg, YoY)

**Learn First:**
- Financial statement structure (P&L, BS, CF)
- Number formats in annual reports
- Currency conventions (Cr, Lac)

**Tests:** `tests/generation/test_numerics.py`

---

### GEN-02: Person 4 - Financial Knowledge Graph & Entity Linking
**Size:** M (3-5 days) | **Due:** Day 14

**What you build:**
- Build knowledge graph from corpus: entities (companies, metrics, periods) + relationships
- Entity linking: map mentions to KG entities ("INFY" → "Infosys", "PBT" → "Profit Before Tax")
- Relationship extraction: "Infosys capex rose" → Entity(Infosys) --trend_up--> Entity(capex)
- Use KG for context enrichment and trend analysis

**Get/Give:**
- Input: `documents: List[str]`
- Output: `FinancialKG` with entities, relationships
- Example: Entity(Infosys) --has_metric--> Entity(Profit) with values {FY24: X, FY25: Y}

**Deliverable:**
- KG built from 6 reports
- >500 entities linked
- Entity linking 99% accurate (manual check 50 entities)
- Relationships captured (capex trends, ratios, etc.)

**Learn First:**
- Knowledge graph construction
- Entity linking techniques
- Financial domain ontology

**Tests:** `tests/generation/test_kg.py`

---

### GEN-03: Person 5 - Contradiction Detection
**Size:** M (3-5 days) | **Due:** Day 7

**What you build:**
- Detect contradictions between claims: "profit was ₹X" vs "profit was ₹Y"
- Compare consolidated vs standalone figures
- Identify ambiguities: "cost was high" (high relative to what?)
- Return contradiction score + details

**Get/Give:**
- Input: `claim1: str, claim2: str`
- Output: `Dict` with is_contradictory: bool, confidence: float, reason: str
- Example: ("profit ₹100", "profit ₹120") → {is_contradictory: true, confidence: 0.95}

**Deliverable:**
- Detect 95% of contradictions
- Low false positive rate (<5%)
- Handle domain-specific contradictions (consolidated vs standalone)

**Learn First:**
- Contradiction detection NLP
- Financial statement types
- When are seeming contradictions actually valid?

**Tests:** `tests/generation/test_contradictions.py`

---

### GEN-04: Person 5 - Consistency Checking & Ambiguity Resolution
**Size:** M (3-5 days) | **Due:** Day 14

**What you build:**
- Check consistency of numerical claims across sources
- Detect ambiguity: "profit" could mean gross/operating/net
- Ask for clarification: show options to user
- Prioritize sources (latest year, consolidated preferred)

**Get/Give:**
- Input: `claims: List[str], context: Dict`
- Output: `Dict` with consistency_score, suggested_clarification
- Example: Shows two profit values, asks "Consolidated or standalone?"

**Deliverable:**
- Consistency checking working
- Ambiguity detection >90% accurate
- Clarification questions clear and helpful

**Tests:** `tests/generation/test_consistency.py`

---

### GEN-05: Person 6 (Lead) - Fine-Tuned 7B LLM & Routing
**Size:** L (5-7 days) | **Due:** Day 14

**What you build:**
- Fine-tune Mistral 7B on financial Q&A (RAFT: Retrieval-Augmented Fine-Tuning)
- Route queries: simple → 7B (fast, cheap), complex → Claude Haiku (accurate)
- Generate answers using context + routing decision
- Measure: 90% cost savings, 80%+ accuracy maintained

**Get/Give:**
- Input: `question: str, context: List[str]`
- Output: `GenerationResult` with answer, model used, tokens, time
- Example: "What was profit?" → 7B model, 50 tokens, $0.00005

**Deliverable:**
- 7B model fine-tuned on 5000 finance examples
- Routing accuracy >90% (simple vs complex classification)
- Cost savings demonstrated: 90% less vs Claude full
- Accuracy not degraded (<2% drop from baseline)

**Learn First:**
- RAFT paper (Retrieval-Augmented Fine-Tuning)
- Fine-tuning 7B models on consumer hardware
- Cost-accuracy tradeoffs

**Tests:** `tests/generation/test_llm.py`

---

### GEN-06: Person 6 - Answer Generation & Claim Extraction
**Size:** M (3-5 days) | **Due:** Day 7

**What you build:**
- Generate answers from context using LLM + routing
- Extract claims from answer: factual assertions that need verification
- Structure answer with citations: link each claim to source hit
- Handle "I don't know" gracefully (don't hallucinate)

**Get/Give:**
- Input: `question: str, context: List[str], model: str`
- Output: `GenerationResult` with answer, claims, tokens, latency
- Example: Generated answer structured with C1, C2 citation markers

**Deliverable:**
- Answers generated from context
- Claims extracted accurately
- Citations linked to source passages
- No hallucinations on simple questions (manual check 50 answers)

**Tests:** `tests/generation/test_generation.py`

---

## TEAM 3: QUALITY WING (2 people, 4 issues)

### QUAL-01: Person 7 (Lead) - Fact Verification & Hallucination Detection
**Size:** M (3-5 days) | **Due:** Day 10

**What you build:**
- Fact-check claims against retrieved passages
- Numerical verification: does claimed number appear in context?
- Entity verification: does entity exist in context?
- Return hallucination rate + suspect phrases

**Get/Give:**
- Input: `answer: str, contexts: List[str]`
- Output: `Dict` with hallucination_rate: float (0.0-1.0), suspect_phrases: List[str]
- Example: "Profit was ₹100" vs contexts → Found in passage, verified

**Deliverable:**
- Hallucination detection >95% accurate
- Low false positive rate (<5%)
- Numerical claims verified correctly
- Handles synonyms (₹ vs INR, Cr vs crore)

**Learn First:**
- FEVER paper (Fact Extraction & Verification)
- Hallucination detection in RAG
- Textual entailment

**Tests:** `tests/quality/test_verification.py`

---

### QUAL-02: Person 7 - Verification Score & Citation Precision
**Size:** M (3-5 days) | **Due:** Day 14

**What you build:**
- Build comprehensive verification result
- Citation precision: does each citation support the claim?
- Track verified vs unverified claims
- Measure fact coverage: what % of claims are from corpus?

**Get/Give:**
- Input: `claims: List[Claim], contexts: List[str]`
- Output: `VerificationResult` with hallucination_rate, verified_claims, confidence_score
- Example: 5 claims, 4 verified → 80% coverage

**Deliverable:**
- Verification results accurate
- Citation precision >90%
- Confidence scores calibrated

**Tests:** `tests/quality/test_verification_result.py`

---

### QUAL-03: Person 8 - Confidence Calibration
**Size:** M (3-5 days) | **Due:** Day 10

**What you build:**
- Compute confidence score (0.0-1.0) combining signals:
  - Retrieval quality: were passages relevant?
  - Citation precision: do citations support claims?
  - Verification score: were claims verified?
  - Multi-source agreement: do multiple sources agree?
- Calibrate on dev set: Brier score <0.1
- Abstention logic: if confidence <0.5, say "I don't know"

**Get/Give:**
- Input: `retrieval_quality, citation_precision, verification_score, multi_source_agreement`
- Output: `confidence_score: float` (0.0-1.0)
- Example: Signals [0.9, 0.95, 0.9, 0.85] → confidence 0.90

**Deliverable:**
- Confidence scores 0.0-1.0 (not always 1.0!)
- Brier score <0.1 on 100 test questions
- Well-calibrated: 80% confident → 80% correct
- Abstention accuracy >90%

**Learn First:**
- Calibration metrics (Brier score, ECE)
- Confidence score combination
- Decision thresholds for abstention

**Tests:** `tests/quality/test_calibration.py`

---

### QUAL-04: Person 8 - Query Reformulation & Intent Classification
**Size:** M (3-5 days) | **Due:** Day 14

**What you build:**
- Classify question intent: simple_lookup vs comparison vs numerical vs trend
- Reformulate ambiguous questions: "What was profit?" → "What was Infosys consolidated profit in FY2025?"
- Disambiguate: show options if multiple interpretations
- Measure: reformulation improves retrieval (recall@10 +5%?)

**Get/Give:**
- Input: `question: str`
- Output: `Dict` with intent, reformulated_query, is_ambiguous, suggestions
- Example: "Compare capex" → intent=comparison, reformulated="Compare capex spending Infosys vs Asian Paints 3-year trend"

**Deliverable:**
- Intent classification >90% accurate
- Query reformulation improves recall by 5-10%
- Disambiguation working (show user options)
- Ambiguity detection >90% accurate

**Learn First:**
- Intent classification in conversational AI
- Query reformulation techniques
- Ambiguity resolution

**Tests:** `tests/quality/test_reformulation.py`

---

## TEAM 4: INFRASTRUCTURE WING (3 people, 4 issues)

### INFRA-01: Person 9 (Lead) - Performance Optimization & Caching
**Size:** M (3-5 days) | **Due:** Day 7

**What you build:**
- Redis caching: cache query results with 1-day TTL
- Embedding caching: cache embeddings for repeated passages
- Vector quantization: reduce embedding size 50% (fp32 → int8)
- Track cache hit rate, measure latency improvements

**Get/Give:**
- Input: Query, context
- Output: Cached result if hit, fresh result if miss
- Example: Same query asked twice → 2nd returns in <50ms

**Deliverable:**
- Caching implemented and working
- Cache hit rate >50% on typical workload
- Embedding quantization reducing size 50%
- Total latency reduced 30-40%

**Learn First:**
- Redis setup and operations
- Cache invalidation strategies
- Vector quantization techniques

**Tests:** `tests/infrastructure/test_caching.py`

---

### INFRA-02: Person 9 - Latency Budget & Measurement
**Size:** M (3-5 days) | **Due:** Day 14

**What you build:**
- Measure latency per pipeline stage
- Set latency budget: target p95 <300ms
- Monitor: track latencies, alert if budget exceeded
- Optimize bottlenecks (usually retrieval & generation)

**Get/Give:**
- Input: Pipeline execution
- Output: Latency breakdown by stage + p95
- Example: Retrieval 85ms + Gen 180ms + Verify 15ms = 280ms total

**Deliverable:**
- Per-stage latency measurement working
- p95 latency <300ms consistently
- Bottlenecks identified and reduced
- Latency traces available for debugging

**Tests:** `tests/infrastructure/test_latency.py`

---

### INFRA-03: Person 10 - Compliance & Audit Trail
**Size:** M (3-5 days) | **Due:** Day 7

**What you build:**
- PII masking: mask email, phone, SSN before logging
- Immutable audit trail: every query/answer logged with timestamp
- Audit logs stored separately (not in cache)
- Multi-tenancy: tenant_id isolation enforced

**Get/Give:**
- Input: Query, answer, tenant_id
- Output: Audit trail entry (masked, timestamped)
- Example: Query logged as {"query_id": "...", "timestamp": "...", "tenant": "..."}

**Deliverable:**
- PII detection working (manual check 20 logs)
- Audit trail 100% coverage
- Logs immutable (append-only storage)
- Multi-tenancy isolation enforced

**Learn First:**
- PII detection patterns
- Audit trail design
- Compliance requirements (GDPR)

**Tests:** `tests/infrastructure/test_compliance.py`

---

### INFRA-04: Person 10 - Query Replay & Data Residency
**Size:** M (3-5 days) | **Due:** Day 14

**What you build:**
- Query replay: retrieve full state of any query from audit trail
- Version tracking: know exactly what happened at each stage
- Data residency: ensure data stays local (not leaked to cloud)
- Compliance demo: "Show me query #123's full history"

**Get/Give:**
- Input: `query_id: str`
- Output: Full query state: question → retrieval → generation → verification
- Example: Replay shows all intermediate results, decisions, scores

**Deliverable:**
- Query replay working
- Full state captured and retrievable
- Data residency enforced (audit log local)
- Compliance ready

**Tests:** `tests/infrastructure/test_replay.py`

---

### INFRA-05: Person 11 - Langfuse Tracing & Observability
**Size:** M (3-5 days) | **Due:** Day 10

**What you build:**
- Langfuse integration: trace every query through all stages
- Structured logging: JSON logs with query_id, latency, tokens, cost
- Trace URL: clickable link to full trace visualization
- Debug UI: inspect any query's decisions, scores, context

**Get/Give:**
- Input: Pipeline execution
- Output: Langfuse trace URL + local debug data
- Example: Trace shows retrieval hits ranked, generation tokens used, verification results

**Deliverable:**
- Langfuse tracing working (100% queries traced)
- Traces readable and useful (stage names, scores, timings)
- Debug UI accessible
- Trace data persists for 30 days

**Learn First:**
- Langfuse API & integration
- Tracing best practices
- Debug UI design

**Tests:** `tests/infrastructure/test_tracing.py`

---

### INFRA-06: Person 11 - Metrics & Cost Tracking
**Size:** M (3-5 days) | **Due:** Day 14

**What you build:**
- Metrics dashboard: accuracy, latency, hallucination_rate, cost per query
- Cost tracking: break down costs (embedding, LLM, re-ranking)
- Alerting: alert if accuracy drops or latency spikes
- Cost demo: show 90% savings vs Claude full model

**Get/Give:**
- Input: Pipeline metrics
- Output: Metrics stored + dashboard data + alerts
- Example: Query cost: embeddings $0.00001 + LLM $0.00004 = $0.00005 total

**Deliverable:**
- Metrics collected (accuracy, latency, cost, hallucination)
- Dashboard live with real-time updates
- Alerts configured and tested
- Cost breakdown clear and accurate
- 90% cost savings verified on 100 queries

**Learn First:**
- Metrics design for RAG
- Cost modeling
- Dashboard creation

**Tests:** `tests/infrastructure/test_metrics.py`

---

## Summary

- **22 issues total** (6 retrieval, 8 generation, 4 quality, 4 infrastructure)
- **12 people** (Person 1-11, some people own multiple issues)
- **3-week timeline**: Day 1 stubs, Week 1-3 replace stubs, Week 3 MVP demo
- **Green CI day 1**: All tests pass with stubs
- **Clear deliverables**: Each issue has measurable success criteria

## How to Use This File

1. Create 22 GitHub issues (one per issue listed above)
2. Assign each person to their issues
3. Each person:
   - Reads their issue
   - Finds their stub (STUB(ISSUE_ID) marker)
   - Implements the function
   - Writes tests
   - Opens PR, gets reviewed, merges
4. Track progress weekly at team checkpoints
