from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas.content import ContentRequest, ContentResponse
from core.database import get_db
from services.generator import run_langgraph_pipeline
from services.store_results import store_generated_content

router = APIRouter()


@router.post("/generate-content", response_model=ContentResponse)
def generate_content(
    payload: ContentRequest, db: Session = Depends(get_db)
):
    try:
        # Step 1: Run content generation via LangGraph
        state = run_langgraph_pipeline(payload)

        # Step 2: Store generated content in database
        store_result = store_generated_content(state, db)

        # Step 3: Return the final output to frontend
        return ContentResponse(
            status="success",
            message="Content generated and stored.",
            generated=state.multi_lingual_output,
            draft=state.draft,
            seo=state.Seo,
            critique=state.Critique,
            store_status=store_result["status"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
