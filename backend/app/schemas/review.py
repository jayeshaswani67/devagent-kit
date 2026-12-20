from pydantic import BaseModel, Field


class ReviewRequest(BaseModel):
    code: str = Field(min_length=1)
    language: str = "python"


class Finding(BaseModel):
    title: str
    severity: str
    category: str
    line: int
    message: str
    recommendation: str


class ReviewResponse(BaseModel):
    total_findings: int
    findings: list[Finding]