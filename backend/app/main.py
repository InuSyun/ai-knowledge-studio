from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.schemas.summary import SummaryRequest, SummaryResponse

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/v1/summaries", response_model=SummaryResponse)
def create_summary(body: SummaryRequest) -> SummaryResponse:
    return SummaryResponse(
        summary="これはデモ用の応答です。",
        mode=body.mode,
        provider="mock",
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