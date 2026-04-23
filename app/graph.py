from langgraph.graph import StateGraph
from app.schemas import State

from app.nodes.intent import detect_intent
from app.nodes.extract import extract_info
from app.nodes.api_call import call_api
from app.nodes.decision import decision_logic
from app.nodes.response import format_response

def build_graph():

    graph = StateGraph(State)

    graph.add_node("intent", detect_intent)
    graph.add_node("extract", extract_info)
    graph.add_node("api", call_api)
    graph.add_node("decision", decision_logic)
    graph.add_node("response", format_response)

    graph.set_entry_point("intent")

    graph.add_edge("intent", "extract")
    graph.add_edge("extract", "api")
    graph.add_edge("api", "decision")
    graph.add_edge("decision", "response")

    return graph.compile()
