import random
from typing import TypedDict, Literal
from langgraph.graph import StateGraph, START, END

# 定义状态
class State(TypedDict):
    graph_state: str

# 定义节点
def node_1(state: State):
    return {"graph_state": state['graph_state'] + " I am"}

# 条件路由函数
def decide_mood(state: State) -> Literal["happy", "sad"]:
    return random.choice(["happy", "sad"])

def happy(state: State):
    return {"graph_state": state["graph_state"] + " 😊"}

def sad(state: State):
    return {"graph_state": state["graph_state"] + " 😢"}

# 构建 graph
graph = StateGraph(State)

graph.add_node("node_1", node_1)
graph.add_node("happy", happy)
graph.add_node("sad", sad)

graph.add_edge(START, "node_1")

graph.add_conditional_edges(
    "node_1",
    decide_mood,
    {
        "happy": "happy",
        "sad": "sad",
    }
)

graph.add_edge("happy", END)
graph.add_edge("sad", END)

app = graph.compile()

print(app.invoke({"graph_state": "Hello"}))
