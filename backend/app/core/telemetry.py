import os
import logging
from functools import wraps
from typing import Optional, List, Any

logger = logging.getLogger(__name__)

_langfuse_enabled = bool(os.environ.get("LANGFUSE_PUBLIC_KEY"))

def _get_langfuse():
    from langfuse import Langfuse
    return Langfuse(
        public_key=os.environ.get("LANGFUSE_PUBLIC_KEY"),
        secret_key=os.environ.get("LANGFUSE_SECRET_KEY"),
        host=os.environ.get("LANGFUSE_HOST", "http://langfuse-server:3000"),
    )

def create_root_trace(name: str, input: str, user_id: str = "anonymous") -> Any | None:
    """
    🌲 DEEPTREE PRODUCTION TRACING
    Initializes a top-level Langfuse trace for an investment screening run.
    """
    if not _langfuse_enabled: return None
    try:
        lf = _get_langfuse()
        trace = lf.trace(
            name=name,
            input=input,
            user_id=user_id,
            metadata={"source": "M&A_Agent_Portal"}
        )
        lf.flush()
        return trace
    except Exception as e:
        logger.warning(f"Trace initiation failed: {e}")
        return None

def create_request_trace(query: str) -> str | None:
    """Legacy wrapper for backward compatibility."""
    trace = create_root_trace("ma_agent", query)
    return trace.id if trace else None

def get_langfuse_callback(trace_id: str):
    if not _langfuse_enabled or not trace_id:
        return None
    try:
        from langfuse.callback import CallbackHandler
        return CallbackHandler(
            public_key=os.environ.get("LANGFUSE_PUBLIC_KEY"),
            secret_key=os.environ.get("LANGFUSE_SECRET_KEY"),
            host=os.environ.get("LANGFUSE_HOST", "http://langfuse-server:3000"),
            trace_id=trace_id
        )
    except Exception as e:
        logger.warning(f"Could not initialize Langfuse callback: {e}")
        return None

def trace_node(node_name: str):
    def decorator(fn):
        @wraps(fn)
        def wrapper(state, *args, **kwargs):
            trace_id = state.get("trace_id") if isinstance(state, dict) else None
            if not _langfuse_enabled or not trace_id:
                return fn(state, *args, **kwargs)

            # 🛡️ TELEMETRY GATEKEEPER 🛡️
            # We ONLY wrap the tracing logic in a try-except. 
            # If the actual node (fn) fails, we MUST let it escape to stop the graph.
            try:
                lf = _get_langfuse()
                trace = lf.trace(id=trace_id)
                input_data = state.get("query", str(state))[:500]
                span = trace.span(name=node_name, input=input_data)
                
                # EXECUTE NODE
                result = fn(state, *args, **kwargs)
                
                span.end(output=str(result)[:500])
                lf.flush()
                return result
            except Exception as e:
                # If it's a known policy violation or business error, RE-RAISE IMMEDIATELY
                if "AGENT_POLICY_VIOLATION" in str(e) or isinstance(e, ValueError):
                     raise e
                     
                logger.warning(f"Telemetry Span {node_name} failed (continuing node): {e}")
                # If tracing fails but it's not a policy error, we allow the node to try one more time
                return fn(state, *args, **kwargs)
        return wrapper
    return decorator
