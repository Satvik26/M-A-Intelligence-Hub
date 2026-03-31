from pydantic import BaseModel, Field
from typing import Optional, List, Dict

# 🛡️ SOVEREIGN SHIELD MODELS 🛡️
class GuardAudit(BaseModel):
    is_safe: bool = Field(..., description="Is the query legally and ethically compliant for M&A services?")
    rationale: str = Field(..., description="High-compliance reasoning for refusal or acceptance.")
    policy_code: str = Field(..., description="Institutional policy reference code.")

# 🛰️ EXTRACTOR MODELS 🛰️
class FilterSchema(BaseModel):
    industry: str
    location: str
    target_company: Optional[str] = Field(None, description="Specific company name if mentioned")

# 📡 SEARCHER MODELS 📡
class CompanySearchItem(BaseModel):
    name: str = Field(..., description="Legal company name.")
    desc: str = Field(..., description="Two-sentence M&A business summary.")

class SearchSchema(BaseModel):
    companies: List[CompanySearchItem] = Field(description="List of verified company targets from global signals.")
