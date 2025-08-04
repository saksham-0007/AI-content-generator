from typing import List, Dict, Any
from pydantic import BaseModel

class ContentRequest(BaseModel):
    platform: List[str]
    prompt: str
    language: Dict[str, str]
    audience_profile: Dict[str, str]
    company_profile: str
    Product_info: str
    iterations: int

class ContentResponse(BaseModel):
    status: str
    message: str
    generated: Dict[str, str]
    draft: Dict[str, str]
    seo: Dict[str, str]
    critique: Dict[str, str]
    store_status: str
