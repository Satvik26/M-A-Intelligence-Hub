from typing import Optional, List
from sqlmodel import Field, SQLModel
from sqlalchemy import Column
from pgvector.sqlalchemy import Vector

class Company(SQLModel, table=True):
    """
    Standard Relational + Vector model.
    With pgvector, you can query WHERE industry='SaaS'
    AND semantically sort by vector space!
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    industry: str
    location: str
    description: str
    
    # 1536 is the standard dimension for OpenAI text-embedding-3-small
    embedding: Optional[List[float]] = Field(default=None, sa_column=Column(Vector(1536)))
