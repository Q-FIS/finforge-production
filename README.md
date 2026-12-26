# Production RAG: 12 People, 4 Teams, 3 Weeks

A production-grade Finance RAG system built on research-backed features (HyDE, ColBERT, RAFT, FEVER) for Indian Chartered Accountants.

## Quick Start (Day 1)

```bash
# Clone & setup
cd finforge-production
pip install -e ".[dev]"

# Run smoke test (all stubs, CI is green)
pytest tests/test_pipeline.py -v

# Run pipeline with stubs
python -m production_rag.run
```

## Project Structure

```
src/production_rag/
├── retrieval/      ← TEAM 1 (Person 1-3)
├── generation/     ← TEAM 2 (Person 4-6)
├── quality/        ← TEAM 3 (Person 7-8)
├── infrastructure/ ← TEAM 4 (Person 9-11)
├── schema.py       ← Contracts (day 1, never changed)
└── run.py          ← Pipeline orchestration

config.yaml        ← Settings (read by all teams)
issues/            ← 22 GitHub issues for 12 people
```

## The 12 People

### TEAM 1: Retrieval Wing (3 people)
- **Person 1**: Advanced Retrieval + Multi-Modal Tables (RET-01, RET-02)
- **Person 2**: Reranking & Domain Fine-tuning (RET-03, RET-04)
- **Person 3**: HyDE & Query Expansion (RET-05, RET-06)

### TEAM 2: Generation Wing (4 people)
- **Person 4**: Numerical Reasoning + Knowledge Graph (GEN-01, GEN-02)
- **Person 5**: Contradiction Detection (GEN-03, GEN-04)
- **Person 6** (Lead): Fine-Tuned 7B LLM + Routing (GEN-05, GEN-06)

### TEAM 3: Quality Wing (2 people)
- **Person 7** (Lead): Fact Verification (QUAL-01, QUAL-02)
- **Person 8**: Confidence + Query Reformulation (QUAL-03, QUAL-04)

### TEAM 4: Infrastructure Wing (3 people)
- **Person 9** (Lead): Performance & Latency Budget (INFRA-01, INFRA-02)
- **Person 10**: Compliance & Audit Trail (INFRA-03, INFRA-04)
- **Person 11**: Observability & Tracing (INFRA-05, INFRA-06)

## Day 1: Stubs & Green CI

✅ All 22 functions exist as stubs in `retrieval/_stubs.py`, `generation/_stubs.py`, etc.
✅ All stubs return valid fake data
✅ All tests pass
✅ CI is green
✅ Each person finds their stub with `STUB(ID)` marker

## Week 1-3: Replace Stubs

Each person:
1. Reads their issue (`issues/TEAM_X/ISSUE_ID.md`)
2. Finds their stub (`STUB(ISSUE_ID)` marker)
3. Implements the function (keep signature, change body)
4. Writes tests (`tests/<team>/<issue_id>.py`)
5. CI stays green, benchmark improves

## Final: MVP Demo (Week 3)

✅ TEAM 1: Retrieval recall >90%, tables >95%
✅ TEAM 2: LLM deployed, 90% cost savings
✅ TEAM 3: Hallucination <5%, confidence calibrated
✅ TEAM 4: Latency <300ms p95, fully traced

**Success Metrics:**
- Accuracy: 82%
- Latency p95: <300ms
- Hallucination: <5%
- Cost savings: 90% vs Claude
- Cache hit rate: >50%

## Docs

- [Artifact: 12 People Responsibilities](https://claude.ai/artifact/6KW6PcUwaenrNT2DegYDjx)
- Issues: `issues/TEAM_1_RETRIEVAL.md`, `TEAM_2_GENERATION.md`, etc.
- Config: `config.yaml` (all settings centralized, day 1)
