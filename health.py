from typing import Dict, List
from pydantic import BaseModel
import time

class ProviderStats(BaseModel):
    name: str
    last_success: float = 0.0
    error_count: int = 0
    success_count: int = 0
    latency_history: List[float] = []

    @property
    def avg_latency(self) -> float:
        if not self.latency_history: return 0.0
        return sum(self.latency_history) / len(self.latency_history)

    @property
    def health_score(self) -> float:
        """Calculates a health score between 0 and 1."""
        total = self.error_count + self.success_count
        if total == 0: return 1.0
        return self.success_count / total

class HealthMonitor:
    def __init__(self):
        self.stats: Dict[str, ProviderStats] = {}

    def update_stats(self, provider_name: str, success: bool, latency: float):
        if provider_name not in self.stats:
            self.stats[provider_name] = ProviderStats(name=provider_name)
        
        stat = self.stats[provider_name]
        if success:
            stat.success_count += 1
            stat.last_success = time.time()
            stat.latency_history.append(latency)
            if len(stat.latency_history) > 20: stat.latency_history.pop(0)
        else:
            stat.error_count += 1