# app/agents.py
from __future__ import annotations
from typing import TypedDict, Optional, Dict, Any, List
from langgraph.graph import StateGraph, END

from .search import node_search
from .extract import node_extract
from .filter import node_filter
from .summarize import node_summarize
from .publish import node_publish

class State(TypedDict, total=False):
    topic: str
    publish: bool          
    urls: List[str]
    articles_md: str
    filtered_md: str
    summary_markdown: str
    pr_url: Optional[str]

def _should_publish(state: State) -> str:
    return "publish_step" if state.get("publish") else END

def _add_node_compat(g: StateGraph, name: str, func, writes: List[str]):
    try:
        g.add_node(name, func, writes=writes)
    except TypeError:
        g.add_node(name, func)

def build_app():
    g = StateGraph(State)

    _add_node_compat(g, "search",        node_search,    ["urls"])
    _add_node_compat(g, "extract",       node_extract,   ["articles_md"])
    _add_node_compat(g, "filter",        node_filter,    ["filtered_md"])
    _add_node_compat(g, "summarize",     node_summarize, ["summary_markdown"])
    _add_node_compat(g, "publish_step",  node_publish,   ["pr_url"])  # <-- renamed

    g.set_entry_point("search")
    g.add_edge("search", "extract")
    g.add_edge("extract", "filter")
    g.add_edge("filter", "summarize")
    g.add_conditional_edges("summarize", _should_publish, {"publish_step": "publish_step", END: END})
    g.add_edge("publish_step", END)

    return g.compile()

def run_once(topic: Optional[str] = None, publish: bool = False) -> Dict[str, Any]:
    app = build_app()
    initial: State = {"topic": topic or "", "publish": publish}
    final: State = app.invoke(initial)
    return dict(final)
