from langgraph.graph import StateGraph, END
from pydantic import BaseModel
from typing import Optional


class State(BaseModel):
    x: Optional[int] = None
    y: Optional[int] = None


def step1(state: State):
    print("step1 running")
    return state.model_copy(update={"x": 1})


def step2(state: State):
    print("step2 running")
    return state.model_copy(update={"y": state.x + 1})


graph = StateGraph(State)
graph.add_node("step1", step1)
graph.add_node("step2", step2)
graph.set_entry_point("step1")
graph.add_edge("step1", "step2")
graph.add_edge("step2", END)

app = graph.compile()

result = app.invoke(State())
print(result)

