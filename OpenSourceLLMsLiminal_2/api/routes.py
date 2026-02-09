from fastapi import APIRouter, HTTPException
from api.schemas import NewsAnalysisRequest, NewsAnalysisResponse
from core.model_manager import model_manager
from core.utils import build_analysis_prompt, clean_model_output
from core.config import settings

analysis_router = APIRouter(prefix="/tags", tags=["news-analysis"])

@analysis_router.post("", response_model=NewsAnalysisResponse)
async def analyze_news(request: NewsAnalysisRequest):
    try:
        # Build the analysis prompt
        prompt = build_analysis_prompt(
            request.title, 
            request.content, 
            settings.VALID_CATEGORIES
        )
        
        messages = [
            {"role": "user", "content": prompt + "\n /no_think"}
        ]
        
        # Generate response
        raw_response = model_manager.generate_response(messages, settings.MAX_TOKENS)
        
        # Clean and parse the response
        cleaned_response = clean_model_output(raw_response)
        
        # Validate response structure
        if isinstance(cleaned_response, dict):
            if "category" not in cleaned_response or "tags" not in cleaned_response:
                raise HTTPException(
                    status_code=500, 
                    detail=f"Model response missing required fields. Raw: {raw_response}"
                )
            
            return NewsAnalysisResponse(
                category=cleaned_response["category"],
                tags=cleaned_response["tags"],
                raw_response=raw_response
            )
        else:
            raise HTTPException(
                status_code=500, 
                detail=f"Failed to parse model response: {cleaned_response}. Raw: {raw_response}"
            )
            
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")
