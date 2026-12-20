from langgraph.graph import StateGraph, START, END

from app.agents.state import ReviewState
from app.agents.nodes import review_code_node


def build_review_graph():

    workflow = StateGraph(ReviewState)

    workflow.add_node("review_code", review_code_node)

    workflow.add_edge(START, "review_code")
    workflow.add_edge("review_code", END)

    return workflow.compile()


review_graph = build_review_graph()