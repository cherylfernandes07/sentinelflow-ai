import logging
from typing import List
from .providers import LLMProvider, LLMResponse
from .health import HealthMonitor

logger = logging.getLogger(__name__)

class SentinelOrchestrator:
    def __init__(self, providers: List[LLMProvider]):
        self.providers = providers
        self.health_monitor = HealthMonitor()
        self.max_retries = 2

    async def generate_with_failover(self, prompt: str) -> LLMResponse:
        """
        Orchestrates request routing with fallback logic.
        Prioritizes providers based on health and availability.
        """
        tried_providers = set()
        
        # Sort providers by health score (descending)
        sorted_providers = sorted(
            self.providers, 
            key=lambda p: self.health_monitor.stats.get(p.name, {}).health_score if p.name in self.health_monitor.stats else 1.0, 
            reverse=True
        )

        for attempt in range(len(sorted_providers)):
            provider = sorted_providers[attempt]
            tried_providers.add(provider.name)
            
            logger.info(f"Attempting generation with {provider.name} (Attempt {attempt + 1})")
            
            response = await provider.generate(prompt)
            self.health_monitor.update_stats(provider.name, response.success, response.latency)

            if response.success:
                return response
            
            logger.warning(f"Provider {provider.name} failed: {response.error_message}")
            
            # Check if we should retry or fallback
            if attempt >= self.max_retries:
                break

        return LLMResponse(
            content="Service Unavailable: All primary and fallback providers failed to respond.",
            provider="System",
            latency=0,
            success=False,
            error_message="Global orchestration failure."
        )

    def get_system_health(self):
        return {name: stat.health_score for name, stat in self.health_monitor.stats.items()}