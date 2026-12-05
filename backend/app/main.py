import os

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.providers.errors import ProviderError, ProviderTimeoutError
from app.providers.mock import MockProvider
from app.providers.ollama import OllamaProvider
from app.schemas.summary import SummaryRequest, SummaryResponse
from app.services.summary import SummaryServices

app = FastAPI()

raw_origins = os.getenv("CORS_ALLOWED_ORIGIN", "")
allowed_origins = [
    origin.strip() for origin in raw_origins.split(",") if origin.strip()
]

if allowed_origins:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=allowed_origins,
        allow_methods=["POST"],
        allow_headers=["Content-Type"],
    )

provider_setting = os.getenv("SUMMARY_PROVIDER", "mock")

if provider_setting == "mock":
    summary_service = SummaryServices(MockProvider())
elif provider_setting == "ollama":
    summary_service = SummaryServices(OllamaProvider())
else:
    raise ValueError("SUMMARY_PROVIDER は mock または ollama を指定してください。")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/api/v1/summaries", response_model=SummaryResponse)
def create_summary(body: SummaryRequest) -> SummaryResponse:
    return SummaryResponse(
        summary=summary_service.summarize(body.text, body.mode),
        mode=body.mode,
        provider=summary_service.provider_name,
    )


@app.exception_handler(ProviderError)
async def handle_provider_error(
    _request: Request, error: ProviderError
) -> JSONResponse:
    if isinstance(error, ProviderTimeoutError):
        status_code = 504
        code = "PROVIDER_TIMEOUT"
        message = "要約に時間がかかりすぎました。"
    else:
        status_code = 502
        code = "PROVIDER_ERROR"
        message = "要約処理に失敗しました。"

    return JSONResponse(
        status_code=status_code,
        content={"error": {"code": code, "message": message}},
    )


@app.exception_handler(RequestValidationError)
async def handle_invalid_input(
    _request: Request, _error: RequestValidationError
) -> JSONResponse:
    return JSONResponse(
        status_code=422,
        content={
            "error": {
                "code": "INVALID_INPUT",
                "message": "入力文章を確認してください。",
            }
        },
    )
