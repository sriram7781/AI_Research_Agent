from langgraph.graph import (
    StateGraph,
    START,
    MessagesState,
)

from langgraph.prebuilt import (
    ToolNode,
    tools_condition,
)

from langgraph.checkpoint.memory import MemorySaver

from llm import llm_with_tools
from tools import tools


def assistant(state: MessagesState):

    response = llm_with_tools.invoke(state["messages"])

    return {

        "messages": [response]

    }


builder = StateGraph(MessagesState)

builder.add_node(
    "assistant",
    assistant
)

builder.add_node(
    "tools",
    ToolNode(tools)
)

builder.add_edge(
    START,
    "assistant"
)

builder.add_conditional_edges(
    "assistant",
    tools_condition
)

builder.add_edge(
    "tools",
    "assistant"
)

graph = builder.compile(
    checkpointer=MemorySaver()
)