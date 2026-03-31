from typing import List, Optional
from pydantic import BaseModel, Field

class CompanyResult(BaseModel):
    # 🕵️ RECTIFIED PYTHON TYPES
    name: str = Field(..., description="Name of the company")
    score: int = Field(..., description="M&A Fit Score 0-100")
    rationale: str = Field(..., description="Deep audit reasoning")
    revenue: Optional[str] = Field(default="TBD", description="Global revenue estimate")
    ebitda: Optional[str] = Field(default="TBD", description="Global EBITDA estimate")
    growth: Optional[str] = Field(default="15%+", description="YoY Growth signal")
    headcount: Optional[int] = Field(default=0, description="Estimated global employee count")
    multiple: Optional[float] = Field(default=0.0, description="Sector valuation multiple")
    
    # 🌎 DYNAMIC PROOF (v2 Strict Compliant)
    investors: str = Field(..., description="Actual lead investors identified (e.g. Sequoia, A16Z)")
    data_source: str = Field(..., description="Primary News Source (e.g. TechCrunch, Bloomberg)")
    market_cluster: str = Field(..., description="Market position (Leader/Disruptor/Stealth)")

class ScreeningRequest(BaseModel):
    query: str

class ScreeningResponse(BaseModel):
    results: List[CompanyResult]
    latency_ms: int
    total_cost: float
