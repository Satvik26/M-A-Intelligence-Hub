import time
from sqlmodel import create_engine, SQLModel
from sqlalchemy import text
from tenacity import retry, stop_after_attempt, wait_exponential
from app.core.config import settings

# 🏰 SINGLE SOURCE OF TRUTH: 
# We pull the URL directly from the Enterprise Config Engine
DATABASE_URL = settings.DATABASE_URL

# Initialize Engine
engine = create_engine(DATABASE_URL)

@retry(stop=stop_after_attempt(10), wait=wait_exponential(multiplier=2, min=2, max=30))
def init_db():
    """
    🏢 PLATFORM INITIALIZATION HUB
    Creates extensions and schemas permanently.
    Retries with Exponential Backoff to allow Postgres to finish booting.
    """
    print(f"🚀 [DATABASE] Connecting to Cluster at: {DATABASE_URL}")
    try:
        with engine.connect() as conn:
            conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
            conn.commit()
            print("✅ [DATABASE] PGVector Extension Active.")
            
        SQLModel.metadata.create_all(engine)
        print("✅ [DATABASE] Schemas Pushed Successfully.")
    except Exception as e:
        print(f"⚠️ [DATABASE] Connection Loop Failure: {e}")
        raise e
