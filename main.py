from typing import TypedDict
from langgraph.graph import StateGraph, END
import logging

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger(__name__)

class GraphState(TypedDict):
    question: str
    answer: str
    is_valid: bool
    retries: int

def answer_generator(state: GraphState) -> GraphState:
    logger.info(f"Generating answer (attempt {state['retries'] + 1}/2)")

    if state["retries"] == 0:
        answer = "LangGraph is a tool."
    else:
        answer = (
            "LangGraph is a framework built on top of LangChain that allows "
            "developers to define LLM workflows as stateful graphs. "
            "It supports conditional execution, retries, and explicit state "
            "management, making AI systems more reliable and production-ready."
        )

    return {
        "question": state["question"],
        "answer": answer,
        "is_valid": False,
        "retries": state["retries"] + 1
    }

def answer_validator(state: GraphState) -> GraphState:
    return {
        **state,
        "is_valid": bool(state["answer"] and len(state["answer"]) >= 50)
    }

def route_after_validation(state: GraphState):
    if state["is_valid"]:
        logger.info("✓ Answer accepted")
        return END

    if state["retries"] < 2:
        logger.info("✗ Answer invalid, retrying")
        return "answer_generator"

    logger.info("✗ Retry limit reached")
    return END

def build_graph():
    builder = StateGraph(GraphState)

    builder.add_node("answer_generator", answer_generator)
    builder.add_node("answer_validator", answer_validator)

    builder.set_entry_point("answer_generator")
    builder.add_edge("answer_generator", "answer_validator")

    builder.add_conditional_edges(
        "answer_validator",
        route_after_validation
    )

    return builder.compile()

if __name__ == "__main__":
    graph = build_graph()

    result = graph.invoke({
        "question": "What is LangGraph and why is it useful?",
        "answer": "",
        "is_valid": False,
        "retries": 0
    })

    print("\nFINAL OUTPUT\n")
    print("Question:", result["question"])
    print("\nAnswer:\n", result["answer"])
    print("\nRetries:", result["retries"])
    print("Valid:", result["is_valid"])