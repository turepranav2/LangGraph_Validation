from typing import TypedDict
from langgraph.graph import StateGraph, END
import google.generativeai as genai
import os

genai.configure(api_key=os.environ["GOOGLE_API_KEY"])
model = genai.GenerativeModel("gemini-flash-latest")

class GraphState(TypedDict):
    question: str
    answer: str
    is_valid: bool
    retries: int

def answer_generator(state: GraphState) -> GraphState:
    try:
        response = model.generate_content(state["question"])
        answer = response.text.strip()
    except Exception as e:
        print(f"Error generating content: {e}")
        answer = ""

    return {
        "question": state["question"],
        "answer": answer,
        "is_valid": False,
        "retries": state["retries"] + 1
    }

def answer_validator(state: GraphState) -> GraphState:
    return {
        **state,
        "is_valid": bool(state["answer"] and len(state["answer"]) > 50)
    }

def route_after_validation(state: GraphState):
    if state["is_valid"]:
        return END

    if not state["is_valid"] and state["retries"] < 2:
        return "answer_generator"

    return END

builder = StateGraph(GraphState)

builder.add_node("answer_generator", answer_generator)
builder.add_node("answer_validator", answer_validator)

builder.set_entry_point("answer_generator")
builder.add_edge("answer_generator", "answer_validator")

builder.add_conditional_edges(
    "answer_validator",
    route_after_validation
)

graph = builder.compile()

result = graph.invoke({
    "question": "What is LangGraph and why is it useful?",
    "answer": "",
    "is_valid": False,
    "retries": 0
})

print(result)