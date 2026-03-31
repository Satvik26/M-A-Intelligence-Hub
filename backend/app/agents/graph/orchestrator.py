from langgraph.graph import StateGraph, END
from app.agents.graph.state import ScreeningState
from app.agents.graph.nodes import (
    guardrail_node, 
    extraction_node, 
    searcher_node, 
    valuation_node, 
    compliance_judge_node 
)

def build_screening_graph():
    """
    DEEPTREE PRODUCTION GRAPH (v3.1 - Modular & Entity-Locked).
    """
    workflow = StateGraph(ScreeningState)
    
    # 0. Add Security & Intelligence nodes
    workflow.add_node("guardrail", guardrail_node) 
    workflow.add_node("extractor", extraction_node)
    workflow.add_node("searcher", searcher_node)
    workflow.add_node("valuator", valuation_node)
    workflow.add_node("judge", compliance_judge_node)
    
    # 1. Expert Reasoning Path (Governed)
    workflow.set_entry_point("guardrail") # 🛡️ SECURITY FIRST ENTRY 🛡️
    workflow.add_edge("guardrail", "extractor")
    workflow.add_edge("extractor", "searcher")
    workflow.add_edge("searcher", "valuator")
    workflow.add_edge("valuator", "judge")
    workflow.add_edge("judge", END)
    
    return workflow.compile()

# Single-instance boot
screening_agent = build_screening_graph()
