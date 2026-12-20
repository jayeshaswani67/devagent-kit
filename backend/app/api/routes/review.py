from fastapi import APIRouter

from app.schemas.review import (
    ReviewRequest,
    ReviewResponse
)

from app.agents.graph import review_graph


router = APIRouter(prefix="/api/v1/review", tags=["Code Review"])


@router.post("/", response_model=ReviewResponse)
def review_code(request: ReviewRequest):

    result = review_graph.invoke({
        "code": request.code,
        "language": request.language,
        "findings": []
    })

    return {
        "total_findings": len(result["findings"]),
        "findings": result["findings"]
    }