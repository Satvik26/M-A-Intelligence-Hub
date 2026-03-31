from app.agents.strategies.llm_strategy import LLMProvider, OpenAIStrategy
from app.core.resilience import apply_circuit_breaker
from typing import Dict, Type, Any, Optional, List

class AgentFactory:
    """
    The Factory handles construction of complex graph nodes or language models.
    It encapsulates the environment-specific configurations.
    """
    
    _strategies: Dict[str, Type[LLMProvider]] = {
        "openai": OpenAIStrategy,
    }

    @classmethod
    def create_llm_strategy(cls, provider_name: str = "openai", **kwargs) -> LLMProvider:
        strategy_class = cls._strategies.get(provider_name.lower())
        if not strategy_class:
            raise ValueError(f"Unsupported LLM provider: {provider_name}")
            
        return strategy_class(**kwargs)

    @staticmethod
    @apply_circuit_breaker
    def execute_resilient_prompt(
        provider: LLMProvider, 
        prompt: str, 
        schema: Any, 
        callbacks: Optional[List[Any]] = None
    ):
        """
        🚀 RECOVERY CASCADE: If the primary model fails, we attempt 
        an automatic 'Step-Down' to gpt-4o-mini for continuous service.
        """
        try:
            return provider.get_structured_output(prompt=prompt, schema=schema, callbacks=callbacks)
        except Exception as e:
            print(f"⚠️ [FACTORY] Primary model failed: {str(e)}. Triggering Emergency Fallback...")
            
            # EMERGENCY STEP-DOWN: Attempt gpt-4o-mini even if it wasn't the provider's default
            # This ensures that even if GPT-4o is down, the deal pipeline doesn't stop.
            fallback_provider = OpenAIStrategy(model="gpt-4o-mini")
            return fallback_provider.get_structured_output(prompt=prompt, schema=schema, callbacks=callbacks)
