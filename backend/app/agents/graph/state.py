from typing import TypedDict, List, Dict, Any, Optional
from app.domain.schemas import CompanyResult

class FinancialData(TypedDict):
    revenue_estimate: str
    ebitda_estimate: str
    headcount: int
    valuation_multiple: Optional[float]
    growth_rate: str

class ScreeningState(TypedDict):
    """
    Enhanced DeepTree-Grade State definition.
    Shared memory that tracks the full financial due diligence of a target.
    """
    # 1. User Input & Telemetry
    query: str
    trace_id: Optional[str]
    
    # 2. Intermediary Intelligence
    extracted_filters: Optional[Dict[str, Any]]
    raw_companies: List[Dict[str, Any]]
    
    # 3. Deep Financial Reasoning (The "Deep" in DeepTree)
    financial_insights: Dict[str, FinancialData]
    
    # 4. Final Output
    scored_results: List[CompanyResult]
