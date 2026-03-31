from pydantic import BaseModel, Field

class ValuationMetricsSchema(BaseModel):
    revenue: str = Field(..., description="ESTIMATED REVENUE OR ARR. If found in news (e.g. '$3.4B ARR'), use that and label it (Est. ARR). If totally unknown, use 'TBD (Private)'.")
    ebitda: str = Field(..., description="EBITDA estimate or 'N/A' if unknown.")
    growth: str = Field(..., description="YoY Growth or 'High Signal' from latest round.")
    headcount: int = Field(..., description="Total employee count")
    multiple: float = Field(..., description="Sector multiple")
    investors: str = Field(..., description="Verified lead investors from news (e.g. A16Z, Sequoia)")
    market_cluster: str = Field(..., description="Positioning (Leader/Disruptor/Stealth)")
    data_source: str = Field(..., description="Source (e.g. TechCrunch, Bloomberg)")

class ComplianceAuditSchema(BaseModel):
    is_accurate: bool = Field(..., description="Did you find HARD NUMBERS OR ARR relative to news?")
    risk_score: int = Field(..., description="Hallucination risk rank 0-100")
    audit_notes: str = Field(..., description="Auditor's justification")
