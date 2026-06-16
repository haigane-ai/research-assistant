from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from typing import TypedDict

# Define the state
class State(TypedDict):
    question: str
    answer: str
    approved: bool

# Initialize the LLM
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# Node 1: Generate answer using LLM
def generate_answer(state: State):
    response = llm.invoke(state["question"])
    return {"answer": response.content}

# Node 2: Human approval (this pauses the graph)
def human_approval(state: State):
    # This node will be interrupted
    pass

# Decide what to do after human input
def should_continue(state: State):
    if state.get("approved"):
        return END
    else:
        return "generate_answer"

# Build the graph
graph = StateGraph(State)

graph.add_node("generate_answer", generate_answer)
graph.add_node("human_approval", human_approval)

graph.add_edge(START, "generate_answer")
graph.add_edge("generate_answer", "human_approval")

graph.add_conditional_edges(
    "human_approval",
    should_continue,
    {
        END: END,
        "generate_answer": "generate_answer"
    }
)

# Compile the graph with interrupt (Human-in-the-Loop)
graph = graph.compile(interrupt_before=["human_approval"])
