from pydantic import BaseModel, Field, HttpUrl
from typing import Literal

Classification = Literal["CONFIRMED", "DOCUMENTED", "TESTIMONY", "HYPOTHESIS", "DISPUTED", "UNVERIFIED"]
class CaseCreate(BaseModel):
    title: str = Field(min_length=3, max_length=255)
    country: str | None = Field(default=None, max_length=100)
    category: str = "true_crime"
class ClaimCreate(BaseModel):
    text: str = Field(min_length=3, max_length=10000)
    classification: Classification = "UNVERIFIED"
    source_id: int | None = None
class ResearchRequest(BaseModel):
    query: str = Field(min_length=3, max_length=500)
    country: str | None = None
    approve_external_collection: bool = False
