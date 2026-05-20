from src.tools.file_tools import (
    run_static_analysis,
    lookup_cwe,
    check_cyclomatic_complexity,
    lookup_style_guide,
    get_coverage_report,
)


def test_static_analysis_returns_findings():
    result = run_static_analysis("x = 1", "python")
    assert "findings" in result
    assert "severity_counts" in result


def test_cwe_lookup_returns_string():
    result = lookup_cwe("CWE-89")
    assert "CWE-89" in result


def test_complexity_returns_grade():
    result = check_cyclomatic_complexity("def foo(): pass")
    assert "complexity" in result
    assert "grade" in result


def test_style_guide_lookup():
    result = lookup_style_guide("python", "naming")
    assert isinstance(result, str)
    assert len(result) > 0


def test_coverage_report():
    result = get_coverage_report("tests/test_foo.py")
    assert "line_coverage" in result
    assert 0.0 <= result["line_coverage"] <= 1.0
