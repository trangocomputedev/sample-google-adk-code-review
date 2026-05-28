# Sample Google ADK Code Review Pipeline

[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)

An automated code review pipeline built with [Google Agent Development Kit (ADK)](https://github.com/google/adk-python). Accepts a pull request diff and produces a structured JSON review covering security, performance, style, and test coverage. Serves as a canonical example of Google ADK features and as a test fixture for the AI Workflow Visualizer.

## Architecture

```
[CodeReviewOrchestrator]  (SequentialAgent)
        │
        ▼
[InputSanitizerAgent]  (LlmAgent + before_model_callback: scrub PII)
        │
        ▼
[ParallelReviewAgent]  (ParallelAgent)
    ├──▶ [SecurityReviewAgent]    ──uses── (StaticAnalysisTool, CWETool)
    ├──▶ [PerformanceReviewAgent] ──uses── (ComplexityTool)
    ├──▶ [StyleReviewAgent]       ──uses── (StyleGuideTool)
    └──▶ [TestCoverageAgent]      ──uses── (CoverageReportTool)
        │
        ▼
[SynthesisAgent]  (LlmAgent + after_model_callback: validate JSON output)
        │
        ▼
[output: structured review JSON]
```

## Features Demonstrated

| Google ADK Feature | Location |
|---|---|
| `LlmAgent(name, model, instruction, tools)` | `src/agents.py` |
| `SequentialAgent(name, sub_agents)` | `src/agents.py` |
| `ParallelAgent(name, sub_agents)` | `src/agents.py` |
| `FunctionTool(fn)` | `src/tools/file_tools.py` |
| `before_model_callback` | `src/callbacks.py` + `src/agents.py` |
| `after_model_callback` | `src/callbacks.py` + `src/agents.py` |
| Multiple Gemini model tiers (flash vs. pro) | `src/agents.py` |
| `InMemorySessionService` | `main.py` |
| `Runner` + async execution | `main.py` |
| Sub-agent nesting (3 levels deep) | `src/agents.py` |

## Quickstart

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set credentials
cp .env.example .env
# Fill in GOOGLE_API_KEY (Gemini API key from Google AI Studio)

# 3. Review a diff
python main.py sample_diffs/python_vulnerable.diff
```

## Output Format

```json
{
  "overall_score": 4,
  "summary": "Critical SQL injection vulnerabilities found. Do not merge.",
  "findings": [
    {
      "cwe_id": "CWE-89",
      "severity": "HIGH",
      "line": 9,
      "description": "User input directly interpolated into SQL query",
      "recommendation": "Use parameterized queries: execute('... WHERE id = ?', (user_id,))"
    }
  ],
  "approved": false,
  "required_changes": ["Fix SQL injection in get_user()", "Remove hardcoded SECRET_KEY"],
  "suggestions": ["Consider adding rate limiting to delete_user()"]
}
```

## Sample Diffs

| File | Description |
|---|---|
| `sample_diffs/python_vulnerable.diff` | Python diff with SQL injection (CWE-89) and hardcoded secret |
| `sample_diffs/typescript_clean.diff` | Clean TypeScript utility — should produce no findings |

## Tests

```bash
pytest tests/ -v
```

## Project Structure

```
src/
├── agents.py       # All agent definitions — the file the visualizer parses
├── callbacks.py    # before/after model callbacks (PII scrubbing, JSON validation)
└── tools/
    └── file_tools.py   # FunctionTool definitions
sample_diffs/       # Example PR diffs for testing
tests/
main.py
```

---

Built by [Trango Compute](https://trango-compute.com)
