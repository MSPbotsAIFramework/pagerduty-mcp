"""PerCallClient / PagerDutyClient.request as used by the spec-generated tools."""
import asyncio

import httpx
import pytest

from pagerduty_mcp.api import ApiError, PagerDutyClient, PerCallClient
from pagerduty_mcp.config import Settings
from pagerduty_mcp.credentials import Credentials

CREDS = Credentials(api_key="tok", from_email="ops@example.test")


def _client(handler):
    return PerCallClient(CREDS, Settings(), transport=httpx.MockTransport(handler))


def test_header_override_and_auth():
    def handler(req):
        assert req.headers["Authorization"] == "Token token=tok" and req.headers["From"] == "other@example.test"
        assert req.url.path == "/incidents/P1"
        return httpx.Response(200, json={"incident": {}})

    asyncio.run(_client(handler).request("PUT", "/incidents/P1", json_body={"a": 1}, headers={"From": "other@example.test"}))


def test_write_is_not_retried_but_get_is(monkeypatch):
    async def fast(*a, **k):
        return None

    monkeypatch.setattr(asyncio, "sleep", fast)
    calls = {"n": 0}

    def handler(req):
        calls["n"] += 1
        return httpx.Response(503, json={})

    with pytest.raises(ApiError) as e:
        asyncio.run(_client(handler).request("POST", "/incidents", json_body={}))
    assert calls["n"] == 1 and e.value.status_code == 503
    calls["n"] = 0
    with pytest.raises(ApiError):
        asyncio.run(_client(handler).request("GET", "/incidents"))
    assert calls["n"] > 1
