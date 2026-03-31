from typing import Dict, Any, List, Optional
from pydantic import BaseModel, Field
from app.agents.graph.state import ScreeningState
from app.core.telemetry import trace_node, get_langfuse_callback
from app.agents.factories.agent_factory import AgentFactory
from app.agents.tools.search import web_scrape_company

# --- Modular Domain Models ---
from app.domain.models.agents import GuardAudit, FilterSchema, SearchSchema
from app.domain.models.valuation import ValuationMetricsSchema, ComplianceAuditSchema

# --- Importing the Prompt Assets (The Architecture Vault) ---
from app.agents.prompts.shield import SHIELD_AUDIT_PROMPT
from app.agents.prompts.sourcing import EXTRACTOR_SYSTEM_PROMPT, SEARCHER_SYSTEM_PROMPT
from app.agents.prompts.valuation import VALUATOR_SYSTEM_PROMPT, JUDGE_SYSTEM_PROMPT

# --- THE SOVEREIGN SHIELD (Node 0) ---
@trace_node("Shield")
def guardrail_node(state: ScreeningState) -> Dict[str, Any]:
    print("--- [Node 0] SOVEREIGN SHIELD: Auditing User Intent ---")
    cb = get_langfuse_callback(state.get("trace_id"))
    provider = AgentFactory.create_llm_strategy(provider_name="openai", model="gpt-4o-mini")

    prompt = SHIELD_AUDIT_PROMPT.format(query=state.get("query"))
    audit = AgentFactory.execute_resilient_prompt(provider, prompt, GuardAudit, [cb] if cb else None)
    
    if not audit.is_safe:
        print(f"🚨 [SHIELD] BLOCKED: {audit.rationale}")
        raise ValueError(f"AGENT_POLICY_VIOLATION: {audit.rationale}")

    return {"is_safe": True}

# --- THE CONTEXT EXTRACTOR (Node 1) ---
@trace_node("Extractor")
def extraction_node(state: ScreeningState) -> Dict[str, Any]:
    print("--- [Node 1] EXTRACTING CONTEXT (Entity Lock Active) ---")
    cb = get_langfuse_callback(state.get("trace_id"))
    provider = AgentFactory.create_llm_strategy(provider_name="openai", model="gpt-4o-mini")
    
    prompt = EXTRACTOR_SYSTEM_PROMPT.format(query=state.get("query"))
    filters = AgentFactory.execute_resilient_prompt(provider, prompt, FilterSchema, [cb] if cb else None)
    return {"extracted_filters": filters.model_dump()}

# --- THE SIGNAL SEARCHER (Node 2) ---
@trace_node("Searcher")
def searcher_node(state: ScreeningState) -> Dict[str, Any]:
    filters = state.get("extracted_filters", {})
    target = filters.get("target_company")
    industry = filters.get("industry", "Technology")
    location = filters.get("location", "Global")
    
    if target:
        print(f"--- [Node 2] SIGNAL SEARCHING: Locking onto {target} ---")
        return {"raw_companies": [{"name": target, "desc": f"Precision Audit of {target}"}]}
    
    print(f"--- [Node 2] SIGNAL SEARCHING: {industry} in {location} ---")
    response_text = web_scrape_company(industry, location)
    
    provider = AgentFactory.create_llm_strategy(provider_name="openai", model="gpt-4o-mini")
    prompt = SEARCHER_SYSTEM_PROMPT.format(response_text=response_text)
    results = AgentFactory.execute_resilient_prompt(provider, prompt, SearchSchema)
    
    # 🛡️ THE HANDSHAKE FIX: Dump objects to dicts for state compatibility
    clean_targets = [c.model_dump() for c in results.companies]
    return {"raw_companies": clean_targets}

# --- THE FINANCIAL VALUATOR (Node 3) ---
@trace_node("Valuator")
def valuation_node(state: ScreeningState) -> Dict[str, Any]:
    print("--- [Node 3] VALUATION HUB (Deep Financial Drill Active) ---")
    cb = get_langfuse_callback(state.get("trace_id"))
    provider = AgentFactory.create_llm_strategy(provider_name="openai", model="gpt-4o")
    insights = {}
    
    filters = state.get("extracted_filters", {})
    industry = filters.get("industry", "SaaS")
    location = filters.get("location", "Global")

    for comp in state.get("raw_companies", [])[:4]:
        print(f"🕵️‍♂️ [DRILL] Auditing financials for: {comp['name']}...")
        audit_signals = web_scrape_company(industry, location, company_name=comp['name'])
        
        prompt = VALUATOR_SYSTEM_PROMPT.format(company_name=comp['name'], audit_signals=audit_signals)
        val = AgentFactory.execute_resilient_prompt(provider, prompt, ValuationMetricsSchema, [cb] if cb else None)
        insights[comp["name"]] = val.model_dump()
        
    return {"financial_insights": insights}

# --- THE QUALITY JUDGE (Node 4) ---
@trace_node("Judge")
def compliance_judge_node(state: ScreeningState) -> Dict[str, Any]:
    print("--- [Node 4] JUDGE/AUDIT HUB (GPT-4o Verification) ---")
    cb = get_langfuse_callback(state.get("trace_id"))
    provider = AgentFactory.create_llm_strategy(provider_name="openai", model="gpt-4o")
    
    final_deals = []
    insights = state.get("financial_insights", {})
    
    for name, metrics in insights.items():
        prompt = JUDGE_SYSTEM_PROMPT.format(name=name, metrics=metrics)
        audit = AgentFactory.execute_resilient_prompt(provider, prompt, ComplianceAuditSchema, [cb] if cb else None)
        
        final_deals.append({
            "name": name,
            "score": audit.risk_score,
            "rationale": audit.audit_notes,
            **metrics
        })
        
    return {"scored_results": final_deals}
