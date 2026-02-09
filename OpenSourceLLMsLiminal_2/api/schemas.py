from pydantic import BaseModel, Field
from typing import List, Optional
from core.config import settings

class NewsAnalysisRequest(BaseModel):
    title: str = Field(..., min_length=1, description="عنوان الخبر")
    content: str = Field(..., min_length=1, description="محتوى الخبر")

class NewsAnalysisResponse(BaseModel):
    category: str
    tags: List[str]
    model: str = settings.MODEL_NAME
    raw_response: Optional[str] = None
  
