import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """
    🏢 ENTERPRISE CONFIGURATION ENGINE
    Handles all environment variables with type safety.
    """
    PROJECT_NAME: str = "DeepTree M&A Hub"
    API_V1_STR: str = "/api/v1"
    
    # 🏙️ THE DATA TIER
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://user:pass@ma_agent_db:5432/m_and_a")
    REDIS_HOST: str = os.getenv("REDIS_HOST", "ma_agent_redis")

    # 🦅 THE AI TIER
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY")
    TAVILY_API_KEY: str = os.getenv("TAVILY_API_KEY")

    # 🔭 THE TELEMETRY TIER
    LANGFUSE_PUBLIC_KEY: str = os.getenv("LANGFUSE_PUBLIC_KEY")
    LANGFUSE_SECRET_KEY: str = os.getenv("LANGFUSE_SECRET_KEY")
    LANGFUSE_HOST: str = os.getenv("LANGFUSE_HOST", "http://ma_langfuse_server:3000")

settings = Settings()
