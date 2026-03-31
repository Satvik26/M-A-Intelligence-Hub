import time
import json
import redis
import os
from fastapi import APIRouter, HTTPException
from app.domain.schemas import ScreeningRequest, ScreeningResponse
from app.agents.graph.orchestrator import screening_agent
from app.core.telemetry import create_root_trace

# --- High-Performance Redis Initialization ---
REDIS_HOST = os.getenv("REDIS_HOST", "ma_agent_redis") # Internal Docker hostname
cache = redis.Redis(host=REDIS_HOST, port=6379, db=0, decode_responses=True)

router = APIRouter()

@router.post("/", response_model=ScreeningResponse)
async def screen_targets(request: ScreeningRequest):
    """
    DEEPTREE PRODUCTION ENDPOINT.
    Optimized for institutional speed and reliability.
    """
    start_time = time.time()
    
    # 🚀 1. REDIS CACHE HIT CHECK (Latency: <5ms)
    cache_key = f"screen:{request.query.lower().strip()}"
    try:
        cached_data = cache.get(cache_key)
        if cached_data:
            print("⚡ [REDIS] CACHE HIT! Returning instant verdict...")
            parsed = json.loads(cached_data)
            return ScreeningResponse(
                results=parsed["results"],
                latency_ms=int((time.time() - start_time) * 1000),
                total_cost=0.0 
            )
    except Exception as e:
        print(f"⚠️ Redis Warning: {e}")

    # 🌊 2. CACHE MISS: Deploy Intelligence Units
    print("🌊 [LANGGRAPH] CACHE MISS: Scaling Neural Units...")
    
    # 🛡️ THE UPGRADED TRACER HANDSHAKE
    trace = create_root_trace(
        name="DeepTree Screening Run",
        input=request.query,
        user_id="anonymous"
    )
    
    try:
        initial_state = {
            "query": request.query,
            "trace_id": trace.id if trace else None,
            "raw_companies": [],
            "scored_results": [],
            "financial_insights": {}
        }
        
        # Deploy Swarm logic
        final_state = screening_agent.invoke(initial_state)
        
        response_data = {
            "results": final_state.get("scored_results", []),
            "latency_ms": int((time.time() - start_time) * 1000),
            "total_cost": 0.04
        }
        
        # 💾 3. SEED THE VERDICT (24h TTL)
        try:
            cache.setex(cache_key, 86400, json.dumps(response_data))
        except Exception as e:
            print(f"⚠️ Redis Write Failure: {e}")
        
        return ScreeningResponse(**response_data)
        
    except Exception as e:
        error_msg = str(e)
        print(f"🚨 AGENT FAILURE: {error_msg}")
        
        # 🛡️ SOVEREIGN SHIELD: Handle Policy Violations Gracefully
        if "AGENT_POLICY_VIOLATION" in error_msg:
            clean_msg = error_msg.replace("AGENT_POLICY_VIOLATION: ", "🛡️ POLICY VIOLATION: ")
            raise HTTPException(status_code=400, detail=clean_msg)
            
        raise HTTPException(status_code=500, detail="Intelligence Swarm Failed.")
