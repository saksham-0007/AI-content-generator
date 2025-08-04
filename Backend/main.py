from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from starlette.responses import JSONResponse
import logging
import uvicorn

from api.v1.api import api_router

from core.config import settings

# Initialize logger
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="AI Multilingual Content Generation System",
    description="A LangGraph-powered system for generating, critiquing, translating, and optimizing social media content using LLMs.",
    version="1.0.0",
    docs_url="/api/docs",       # Swagger UI
    redoc_url="/api/redoc",     # ReDoc UI
    openapi_url="/api/openapi.json"
)

# CORS config (allow frontend like React/Streamlit to connect)
origins = [
    "http://localhost:3000",        # React Frontend (Dev)
    "http://localhost:8501",        # Streamlit (Optional)
    "https://your-production-url.com"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],           # GET, POST, PUT, DELETE
    allow_headers=["*"],           # Authorization, Content-Type, etc.
)

# Include main router
app.include_router(api_router, prefix="/api/v1")

# Health check
@app.get("/", tags=["Health"])
def health_check():
    logger.info("Health check requested.")
    return JSONResponse(content={"status": "Backend is running ✅"}, status_code=200)


# For local testing
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
