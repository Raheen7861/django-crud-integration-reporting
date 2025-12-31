# apps/integrations/clients.py
from dataclasses import dataclass
from typing import Any, Dict
import requests


@dataclass(frozen=True)
class ExchangeRateClient:
    base_url: str = "https://api.frankfurter.dev"  # switched from exchangerate.host

    def fetch_latest(self, base: str) -> Dict[str, Any]:
        """
        Returns JSON like:
        {
          "amount": 1.0,
          "base": "USD",
          "date": "2025-12-31",
          "rates": {"EUR": 0.91, ...}
        }
        """
        resp = requests.get(
            f"{self.base_url}/v1/latest",
            params={"from": base},   # Frankfurter uses `from`, not `base`
            timeout=15,
        )
        resp.raise_for_status()
        return resp.json()
