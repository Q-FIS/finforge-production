"""Smoke tests - CI is GREEN on Day 1 (all stubs). Teams gradually replace stubs."""

import pytest
from production_rag.run import run_pipeline
from production_rag.schema import FinalAnswer


def test_smoke_run_pipeline():
    """Test that full pipeline runs without error (stubs day 1)."""
    result = run_pipeline("What was Infosys profit in FY2025?")
    assert result.status in ["answered", "error"]
    assert result.query_id is not None
    assert result.timestamp is not None


def test_pipeline_returns_final_answer():
    """Test that pipeline returns FinalAnswer object."""
    result = run_pipeline("How much did Infosys spend on capex?")
    assert isinstance(result, FinalAnswer)
    assert hasattr(result, 'answer')
    assert hasattr(result, 'confidence')
    assert hasattr(result, 'citations')


def test_pipeline_metrics():
    """Test that metrics are recorded."""
    result = run_pipeline("Compare profit across companies")
    assert result.total_time_ms > 0
    assert result.retrieval_time_ms >= 0
    assert result.generation_time_ms >= 0


def test_pipeline_multi_tenancy():
    """Test multi-tenancy (tenant_id isolation)."""
    result1 = run_pipeline("Test query", tenant_id="tenant_1")
    result2 = run_pipeline("Test query", tenant_id="tenant_2")

    assert result1.tenant_id == "tenant_1"
    assert result2.tenant_id == "tenant_2"
    # Different queries should have different IDs
    assert result1.query_id != result2.query_id


def test_pipeline_cost_tracking():
    """Test that costs are tracked."""
    result = run_pipeline("What was the revenue?")
    assert result.cost_usd >= 0.0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
