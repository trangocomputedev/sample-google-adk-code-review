import re
import json
from google.adk.agents import CallbackContext
from google.adk.models import LlmResponse, LlmRequest


def scrub_pii_callback(callback_context: CallbackContext, llm_request: LlmRequest) -> LlmRequest | None:
    """Before-model callback: remove email addresses and API keys from input."""
    sanitized = llm_request.model_copy(deep=True)
    for msg in sanitized.messages:
        msg.content = re.sub(
            r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
            '[EMAIL]',
            msg.content,
        )
        msg.content = re.sub(
            r'(?i)(api[_-]?key|secret|token)\s*[:=]\s*\S+',
            r'\1=[REDACTED]',
            msg.content,
        )
    return sanitized


def validate_json_output_callback(callback_context: CallbackContext, llm_response: LlmResponse) -> LlmResponse | None:
    """After-model callback: ensure synthesis output is valid JSON."""
    try:
        json.loads(llm_response.content)
        return None  # pass through unchanged
    except json.JSONDecodeError:
        fixed = json.dumps({"summary": llm_response.content, "findings": []})
        return llm_response.model_copy(update={"content": fixed})
