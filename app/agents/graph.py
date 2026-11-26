
from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from app.agents.coder import generate_code
from app.agents.tester import check_code
from app.agents.debugger import fix_code


class AgentState(TypedDict):
    user_request: str
    plan: str
    code: str
    test_result: dict
    attempts: int


def coder_node(state: AgentState):

    code = generate_code(
        state["user_request"],
        state.get("plan", "")
    )

    return {"code": code}


def tester_node(state: AgentState):

    result = check_code(state["code"])

    print("TEST RESULT:", result)

    return {"test_result": result}


def debugger_node(state: AgentState):

    error_message = state["test_result"]["message"]

    fixed_code = fix_code(
        state["code"],
        error_message
    )

    return {
        "code": fixed_code,
        "attempts": state.get("attempts", 0) + 1
    }


def decide_next(state: AgentState):

    if state["test_result"]["success"]:
        return "finish"

    if state.get("attempts", 0) >= 2:
        return "finish"

    return "debug"


builder = StateGraph(AgentState)

builder.add_node("coder", coder_node)
builder.add_node("tester", tester_node)
builder.add_node("debugger", debugger_node)

builder.add_edge(START, "coder")
builder.add_edge("coder", "tester")

builder.add_conditional_edges(
    "tester",
    decide_next,
    {
        "debug": "debugger",
        "finish": END
    }
)

builder.add_edge("debugger", "tester")

coding_agent = builder.compile()


def run_agent(user_request: str):

    return coding_agent.invoke({
        "user_request": user_request,
        "plan": "",
        "code": "",
        "test_result": {},
        "attempts": 0
    })
