from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
import logging

logger = logging.getLogger(__name__)

class LLMServiceException(Exception):
    """Wrapper for external LLM API failures"""
    pass

def log_attempt_number(retry_state):
    """Callback to log every time a retry happens"""
    logger.warning(
        f"Retrying LLM API Call. Attempt # {retry_state.attempt_number} led to "
        f"exception: {retry_state.outcome.exception()}"
    )

# Circuit Breaker / Retry Mechanism
# We attempt the call 3 times. We wait 2s, then 4s, then 8s.
# If it fails after 3 times, it trips and raises the exception.
with_llm_resilience = retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=2, min=2, max=10),
    retry=retry_if_exception_type(Exception),
    before_sleep=log_attempt_number,
    reraise=True
)

def apply_circuit_breaker(func):
    """
    A decorator that applies our resilience strategy to any function 
    making an external LLM request.
    """
    return with_llm_resilience(func)
