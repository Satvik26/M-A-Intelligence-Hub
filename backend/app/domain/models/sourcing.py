from typing import List
from pydantic import BaseModel, Field

class SearchItem(BaseModel):
    name: str = Field(..., description="Name of the company")
    desc: str = Field(..., description="Description of the company")

class SearchClean(BaseModel):
    companies: List[SearchItem] = Field(..., description="List of company profiles identified")

class FilterClean(BaseModel): 
    industry: str = Field(..., description="Target industry")
    location: str = Field(..., description="Target location city or region")
