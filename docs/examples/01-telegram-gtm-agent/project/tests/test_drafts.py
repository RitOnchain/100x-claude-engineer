import json

import httpx

from app.drafts import AIDrafter, template_draft
from app.models import Lead

LEAD = Lead(id=1, name="Ada Lovelace", company="Analytical Engines", notes="met at PyCon")


def drafter(handler):
    return AIDrafter(api_key="sk-test", model="test-model",
                     client=httpx.Client(transport=httpx.MockTransport(handler)))


def test_sends_a_valid_request_with_a_timeout():
    seen = {}

    def handler(request):
        seen["url"] = str(request.url)
        seen["headers"] = request.headers
        seen["body"] = json.loads(request.content)
        seen["timeout"] = request.extensions.get("timeout")
        return httpx.Response(200, json={"content": [{"type": "text", "text": "Hi Ada, quick idea for you."}]})

    assert drafter(handler).draft(LEAD) == "Hi Ada, quick idea for you."
    assert seen["url"] == "https://api.anthropic.com/v1/messages"
    assert seen["headers"]["x-api-key"] == "sk-test"
    assert seen["headers"]["anthropic-version"] == "2023-06-01"
    assert seen["body"]["model"] == "test-model"
    assert seen["body"]["max_tokens"] <= 400
    assert "Analytical Engines" in seen["body"]["messages"][0]["content"]
    assert seen["timeout"]["read"] == 20


def test_falls_back_to_template_on_error():
    def handler(request):
        return httpx.Response(529, json={"error": {"type": "overloaded_error"}})

    assert drafter(handler).draft(LEAD) == template_draft(LEAD)


def test_falls_back_to_template_on_timeout():
    def handler(request):
        raise httpx.ReadTimeout("slow", request=request)

    assert drafter(handler).draft(LEAD) == template_draft(LEAD)


def test_template_mentions_the_lead():
    text = template_draft(LEAD)
    assert "Ada" in text and "Analytical Engines" in text
