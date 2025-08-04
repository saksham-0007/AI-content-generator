from schemas.content import ContentRequest
from model.state.model_state import LangraphState
from app.graph import run_langgraph_agent  # Actual graph logic
from typing import Dict


def run_langgraph_pipeline(payload: ContentRequest) -> LangraphState:
    """
    Creates the LangraphState and runs the AI pipeline.
    This simulates or calls the actual LangGraph agent logic.
    """

    # You can also call FAISS or knowledge base here (optional pre-processing)

    # Construct initial state object for LangGraph agent
    initial_state = LangraphState(
        platform=payload.platform,
        prompt=payload.prompt,
        language=payload.language,
        audience_profile=payload.audience_profile,
        company_profile=payload.company_profile,
        Product_info=payload.Product_info,
        Critique={},
        Seo={},
        draft={},
        multi_lingual_output={},
        iterations=payload.iterations,
        history=[]
    )

    # Call LangGraph (or use mock function for now)
    final_state = run_langgraph_agent(initial_state)

    return final_state
