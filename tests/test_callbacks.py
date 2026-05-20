import json
from unittest.mock import MagicMock
from src.callbacks import scrub_pii_callback, validate_json_output_callback


def _make_request(content: str):
    msg = MagicMock()
    msg.content = content
    req = MagicMock()
    req.messages = [msg]
    req.model_copy.return_value = req
    return req


def _make_response(content: str):
    resp = MagicMock()
    resp.content = content
    resp.model_copy.return_value = MagicMock(content=json.dumps({"summary": content, "findings": []}))
    return resp


def test_scrub_email():
    ctx = MagicMock()
    req = _make_request("Contact me at user@example.com for details.")
    result = scrub_pii_callback(ctx, req)
    assert "[EMAIL]" in result.messages[0].content
    assert "user@example.com" not in result.messages[0].content


def test_scrub_api_key():
    ctx = MagicMock()
    req = _make_request("Use api_key=sk-abc123xyz for auth.")
    result = scrub_pii_callback(ctx, req)
    assert "[REDACTED]" in result.messages[0].content


def test_valid_json_passes_through():
    ctx = MagicMock()
    payload = json.dumps({"overall_score": 9, "approved": True})
    resp = _make_response(payload)
    resp.content = payload
    result = validate_json_output_callback(ctx, resp)
    assert result is None


def test_invalid_json_gets_wrapped():
    ctx = MagicMock()
    resp = _make_response("This is plain text not JSON")
    resp.content = "This is plain text not JSON"
    result = validate_json_output_callback(ctx, resp)
    assert result is not None
    parsed = json.loads(result.content)
    assert "summary" in parsed
