from sqlalchemy import Column, Integer, String, Text, DateTime, JSON, ForeignKey
from sqlalchemy.sql import func
from .base import Base

class GeneratedContent(Base):
    __tablename__ = "generated_contents"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    platform = Column(String, nullable=False)
    prompt = Column(Text, nullable=False)
    language = Column(String, nullable=False)
    audience_profile = Column(JSON, nullable=True)
    company_profile = Column(Text, nullable=True)
    product_info = Column(Text, nullable=True)

    draft = Column(JSON, nullable=True)  # Store drafts per platform
    critique = Column(JSON, nullable=True)  # Store critique feedback
    seo = Column(JSON, nullable=True)  # Store SEO feedback
    final_output = Column(JSON, nullable=True)  # Final content result

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())