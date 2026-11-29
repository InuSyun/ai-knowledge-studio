from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.schemas.summary import SummaryRequest, SummaryResponse
from app.providers.mock import MockProvider
from app.services.summary import SummaryServices

app = FastAPI()
mock_provider = MockProvider()
summary_service = SummaryServices(MockProvider())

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

@app.exception_handler(RequestValidationError)
async def handle_invalid_input(
    _request: Request, _error: RequestValidationError
) -> JSONResponse:
    return JSONResponse(
        status_code=422,
        content={
            "error":{
                "code": "INVALID_INPUT",
                "message": "入力文章を確認してください。"
            }
        },
    )