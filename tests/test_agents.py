from src.agents import (
    input_sanitizer,
    security_reviewer,
    performance_reviewer,
    style_reviewer,
    test_coverage_reviewer,
    parallel_reviewer,
    synthesis_agent,
    code_review_orchestrator,
)
from google.adk.agents import LlmAgent, SequentialAgent, ParallelAgent


def test_orchestrator_is_sequential():
    assert isinstance(code_review_orchestrator, SequentialAgent)
    assert code_review_orchestrator.name == "CodeReviewOrchestrator"


def test_orchestrator_has_three_sub_agents():
    assert len(code_review_orchestrator.sub_agents) == 3


def test_parallel_reviewer_has_four_sub_agents():
    assert isinstance(parallel_reviewer, ParallelAgent)
    assert len(parallel_reviewer.sub_agents) == 4


def test_input_sanitizer_has_pii_callback():
    assert input_sanitizer.before_model_callback is not None


def test_synthesis_agent_has_json_callback():
    assert synthesis_agent.after_model_callback is not None


def test_security_reviewer_tools():
    assert len(security_reviewer.tools) == 2


def test_flash_vs_pro_models():
    assert "flash" in input_sanitizer.model
    assert "pro" in synthesis_agent.model
