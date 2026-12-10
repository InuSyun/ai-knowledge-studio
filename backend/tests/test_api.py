import httpx
import pytest
from fastapi.testclient import TestClient

from app import main
from app.providers.mock import MockProvider
from app.providers.ollama import OllamaProvider
from app.services.summary import SummaryServices


@pytest.fixture
def client(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr(main, "summary_service", SummaryServices(MockProvider()))
    with TestClient(main.app) as test_client:
        yield test_client


def test_health(client: TestClient):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.parametrize(
    ("text", "mode"),
    [
        ("キャッシュはデータを再利用します。", "short"),
        ("キャッシュはデータを再利用します。", "detailed"),
        (" " + "あ" * 5000 + " ", "short"),
    ],
    ids=["short", "detailed", "max-length-with-padding"],
)
def test_summary_success(client: TestClient, text: str, mode: str):
    response = client.post(
        "/api/v1/summaries",
        json={"text": text, "mode": mode},
    )

    assert response.status_code == 200
    assert response.json() == {
        "summary": "これはデモ用の応答です。",
        "mode": mode,
        "provider": "mock",
    }


@pytest.mark.parametrize(
    ("text", "mode"),
    [
        ("", "short"),
        ("    ", "short"),
        ("あ" * 5001, "short"),
        ("キャッシュはデータを再利用します。", "unknown"),
    ],
    ids=["empty", "whitespace-only", "too-long", "invalid-mode"],
)
def test_summary_rejects_invalid_input(client: TestClient, text: str, mode: str):
    response = client.post(
        "/api/v1/summaries",
        json={"text": text, "mode": mode},
    )

    assert response.status_code == 422
    assert response.json()["error"]["code"] == "INVALID_INPUT"


@pytest.mark.parametrize(
    ("failure", "status", "code"),
    [
        (httpx.ConnectError, 502, "PROVIDER_ERROR"),
        (httpx.ReadTimeout, 504, "PROVIDER_TIMEOUT"),
    ],
    ids=["connection-failure", "read-timeout"],
)
def test_summary_provider_failure(
    client: TestClient,
    monkeypatch: pytest.MonkeyPatch,
    failure: type[httpx.HTTPError],
    status: int,
    code: str,
    caplog: pytest.LogCaptureFixture,
):
    monkeypatch.setattr(main, "summary_service", SummaryServices(OllamaProvider()))

    def fail_post(*_args, **_kwargs):
        raise failure("Simulated Ollama failure")

    monkeypatch.setattr("app.providers.ollama.httpx.post", fail_post)

    text = "キャッシュはデータを再利用します。"

    with caplog.at_level("INFO", logger="uvicorn.error"):
        response = client.post(
            "/api/v1/summaries",
            json={"text": text, "mode": "short"},
        )

    assert response.status_code == status
    assert response.json()["error"]["code"] == code
    assert f"status={status}" in caplog.text
    assert f"error_code={code}" in caplog.text
    assert text not in caplog.text
