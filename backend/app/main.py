import time
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from prometheus_client import Counter, Histogram, make_asgi_app
from app.api.v1.api import api_router
from app.db.session import init_db

app = FastAPI(
    title="DeepTree M&A Intelligence Hub",
    description="Enterprise Multi-Agent Deal Sourcing Framework",
    version="2.0.0-STABLE",
)

# 📊 ENTERPRISE METRICS (THE PROMETHEUS HUB)
# These allow Grafana to track your 'AI Brain' performance in real-time
DEAL_RESEARCH_COUNT = Counter("deeptree_deals_total", "Total M&A deals researched by the swarm")
DEAL_RESEARCH_LATENCY = Histogram("deeptree_research_seconds", "Latency of the multi-agent sourcing swarm")

# Initialize the Prometheus metrics endpoint /metrics
metrics_app = make_asgi_app()
app.mount("/metrics", metrics_app)

# --- GLOBAL CORS: Institutional Compliance ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.middleware("http")
async def add_metrics_middleware(request: Request, call_next):
    """
    🏢 PLATFORM SRE MIDDLEWARE
    Tracks every deal request and time taken.
    """
    start_time = time.time()
    response = await call_next(request)
    
    if request.url.path in ["/api/v1/screen/", "/api/v1/screen"]:
        DEAL_RESEARCH_COUNT.inc()
        duration = time.time() - start_time
        DEAL_RESEARCH_LATENCY.observe(duration)
        
    return response

@app.on_event("startup")
def on_startup():
    print("🚀 [BOOT] Initializing Production-Grade Agent Infrastructure...")
    init_db()

app.include_router(api_router, prefix="/api/v1")

@app.get("/health")
def health_check():
    return {"status": "operational", "cluster": "sydney-ncr-1"}
