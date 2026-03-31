from fastapi import Request, HTTPException
import time
from collections import defaultdict

# An in-memory fixed-window rate limiter (for Redis we'd use 'redis-py' and a lua script)
# Allowing 5 requests per minute per IP address.
RATE_LIMIT_DURATION = 60
RATE_LIMIT_REQUESTS = 5

class InMemoryRateLimiter:
    def __init__(self):
        self.requests = defaultdict(list)

    def check_rate_limit(self, client_ip: str):
        now = time.time()
        # Clean up old requests
        self.requests[client_ip] = [r for r in self.requests[client_ip] if now - r < RATE_LIMIT_DURATION]
        
        if len(self.requests[client_ip]) >= RATE_LIMIT_REQUESTS:
            raise HTTPException(
                status_code=429, 
                detail="Too many requests. You are being rate limited to protect our LLM API budget."
            )
            
        self.requests[client_ip].append(now)

limiter = InMemoryRateLimiter()

async def rate_limit_middleware(request: Request, call_next):
    # Retrieve client IP
    client_ip = request.client.host if request.client else "127.0.0.1"
    
    # We only strictly rate limit the expensive agent endpoints
    if "/api/v1/screen" in request.url.path:
        limiter.check_rate_limit(client_ip)
        
    response = await call_next(request)
    return response
