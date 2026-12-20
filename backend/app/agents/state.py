from typing import TypedDict


class ReviewState(TypedDict):
    code: str
    language: str
    findings: list[dict]