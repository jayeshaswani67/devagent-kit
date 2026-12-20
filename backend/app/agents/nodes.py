from app.agents.state import ReviewState
from app.services.rule_engine import analyze_code


def review_code_node(state: ReviewState):

    findings = analyze_code(state["code"])

    return {
        "findings": findings
    }