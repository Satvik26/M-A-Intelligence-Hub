import time
import functools
from abc import ABC, abstractmethod
from enum import Enum
from openai import OpenAI
from typing import Type, TypeVar, Optional, List
from pydantic import BaseModel
from app.core.config import settings

T = TypeVar("T", bound=BaseModel)

class LLMProvider(str, Enum):
    OPENAI = "openai"
    ANTHROPIC = "anthropic" # Future-proofing for €80k stack

def resilient_retry(retries: int = 3, delay: int = 2):
    """
    🏢 ENTERPRISE RESILIENCE DECORATOR
    Implements Exponential Backoff for flaky AI APIs.
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for i in range(retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    print(f"⚠️ [RESILIENCE] LLM Strategy Failed (Attempt {i+1}/{retries}): {e}")
                    time.sleep(delay * (i + 1))
            raise last_exception
        return wrapper
    return decorator

class LLMStrategy(ABC):
    @abstractmethod
    def get_structured_output(self, prompt: str, schema: Type[T], callbacks: Optional[List] = None) -> T:
        pass

class OpenAIStrategy(LLMStrategy):
    def __init__(self, model: str = "gpt-4o"):
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = model

    @resilient_retry(retries=3, delay=1)
    def get_structured_output(self, prompt: str, schema: Type[T], callbacks: Optional[List] = None) -> T:
        """
        AI Reasoning Unit with Error Proofing & Type Safety.
        """
        response = self.client.beta.chat.completions.parse(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            response_format=schema,
        )
        return response.choices[0].message.parsed
