from google.adk.tools import FunctionTool


def read_file(path: str) -> str:
    """Read the content of a file by path."""
    with open(path) as f:
        return f.read()


def run_static_analysis(code: str, language: str) -> dict:
    """Run static analysis on code snippet. Returns findings list."""
    # Stub: returns mock bandit/semgrep-style output
    return {"findings": [], "severity_counts": {"HIGH": 0, "MEDIUM": 0, "LOW": 0}}


def lookup_cwe(cwe_id: str) -> str:
    """Look up CWE description by ID (e.g. 'CWE-89')."""
    return f"Description for {cwe_id}"


def check_cyclomatic_complexity(code: str) -> dict:
    """Return cyclomatic complexity metrics for a code block."""
    return {"complexity": 5, "grade": "A"}


def lookup_style_guide(language: str, rule: str) -> str:
    """Return the style guide rule for the given language."""
    return f"Style rule for {language}/{rule}"


def get_coverage_report(test_file: str) -> dict:
    """Return test coverage metrics for the given test file path."""
    return {"line_coverage": 0.82, "branch_coverage": 0.74}


read_file_tool       = FunctionTool(read_file)
static_analysis_tool = FunctionTool(run_static_analysis)
cwe_lookup_tool      = FunctionTool(lookup_cwe)
complexity_tool      = FunctionTool(check_cyclomatic_complexity)
style_guide_tool     = FunctionTool(lookup_style_guide)
coverage_report_tool = FunctionTool(get_coverage_report)
