from typing import Annotated, Literal

from pydantic import BaseModel, StringConstraints


class SummaryRequest(BaseModel):
    text: Annotated[
        str,
        StringConstraints(strip_whitespace=True, min_length=1, max_length=5000),
    ]
    mode: Literal["short", "detailed"]


class SummaryResponse(BaseModel):
    summary: str
    mode: Literal["short", "detailed"]
    provider: str
