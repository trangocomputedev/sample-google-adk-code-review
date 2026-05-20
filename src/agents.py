from google.adk.agents import LlmAgent, SequentialAgent, ParallelAgent
from src.tools import (
    read_file_tool,
    static_analysis_tool,
    cwe_lookup_tool,
    complexity_tool,
    style_guide_tool,
    coverage_report_tool,
)
from src.callbacks import scrub_pii_callback, validate_json_output_callback

input_sanitizer = LlmAgent(
    name="InputSanitizerAgent",
    model="gemini-2.0-flash",
    instruction=(
        "You receive a raw pull request diff. Extract the following structured fields: "
        "language, files_changed, diff_summary. Output JSON only."
    ),
    tools=[read_file_tool],
    before_model_callback=scrub_pii_callback,
)

security_reviewer = LlmAgent(
    name="SecurityReviewAgent",
    model="gemini-2.0-flash",
    instruction=(
        "Review the provided code diff for security vulnerabilities. "
        "Use static analysis and CWE lookups. Return a JSON list of findings "
        "with keys: cwe_id, severity, line, description, recommendation."
    ),
    tools=[static_analysis_tool, cwe_lookup_tool],
)

performance_reviewer = LlmAgent(
    name="PerformanceReviewAgent",
    model="gemini-2.0-flash",
    instruction=(
        "Review the code diff for performance issues: N+1 queries, blocking I/O, "
        "unnecessary allocations, high cyclomatic complexity. Return JSON findings."
    ),
    tools=[complexity_tool],
)

style_reviewer = LlmAgent(
    name="StyleReviewAgent",
    model="gemini-2.0-flash",
    instruction=(
        "Check the code diff against the language's canonical style guide. "
        "Return JSON list of style violations with line numbers."
    ),
    tools=[style_guide_tool],
)

test_coverage_reviewer = LlmAgent(
    name="TestCoverageAgent",
    model="gemini-2.0-flash",
    instruction=(
        "Assess test coverage for the changed code. Identify untested paths. "
        "Return JSON with: coverage_score (0-1), missing_tests list."
    ),
    tools=[coverage_report_tool],
)

parallel_reviewer = ParallelAgent(
    name="ParallelReviewAgent",
    sub_agents=[security_reviewer, performance_reviewer, style_reviewer, test_coverage_reviewer],
)

synthesis_agent = LlmAgent(
    name="SynthesisAgent",
    model="gemini-2.0-pro",
    instruction=(
        "Synthesize all review findings into a final structured code review. "
        "Merge findings from all reviewers, deduplicate, prioritize by severity. "
        "Output a single JSON object with keys: overall_score, summary, findings, "
        "approved (bool), required_changes, suggestions."
    ),
    tools=[],
    after_model_callback=validate_json_output_callback,
)

code_review_orchestrator = SequentialAgent(
    name="CodeReviewOrchestrator",
    sub_agents=[input_sanitizer, parallel_reviewer, synthesis_agent],
)
