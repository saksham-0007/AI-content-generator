from sqlalchemy.orm import Session
from models.generated_content import GeneratedContent
from utils.common import get_current_timestamp, generate_unique_id


def store_generated_content(state, db: Session):
    """
    Stores the final generated content run into the database.
    Accepts LangGraphState and SQLAlchemy DB session.
    """
    try:
        for platform in state.platform:
            new_content = GeneratedContent(
                content_id=generate_unique_id("content"),
                platform=platform,
                prompt=state.prompt,
                company_profile=state.company_profile,
                product_info=state.Product_info,
                language=state.language.get(platform, "en"),
                audience=state.audience_profile.get(platform, ""),
                draft=state.draft.get(platform, ""),
                critique=state.Critique.get(platform, ""),
                seo=state.Seo.get(platform, ""),
                multilingual_output=state.multi_lingual_output.get(platform, ""),
                created_at=get_current_timestamp(),
                iterations=state.iterations
            )
            db.add(new_content)

        db.commit()
        return {"status": "success", "message": "Content stored successfully."}
    except Exception as e:
        db.rollback()
        return {"status": "error", "message": f"Failed to store content: {str(e)}"}
