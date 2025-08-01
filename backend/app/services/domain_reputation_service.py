import httpx
import re
from typing import Optional, List
from ..core.models import DomainReputationData
from ..core.config import settings


class DomainReputationService:
    def __init__(self):
        self.base_url = "https://api.abuseipdb.com/api/v2"
        self.api_key = settings.abuseipdb_api_key

    def is_valid_domain(self, domain: str) -> bool:
        """Validate domain format"""
        pattern = r'^[a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?(\.[a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?)*$'
        return bool(re.match(pattern, domain))

    async def get_domain_reputation(self, domain: str) -> Optional[DomainReputationData]:
        """Get domain reputation and threat intelligence"""
        if not self.is_valid_domain(domain):
            return None

        if not self.api_key:
            # Return mock data for development/testing
            return self._get_mock_domain_reputation(domain)

        try:
            async with httpx.AsyncClient() as client:
                # Check domain reputation using AbuseIPDB or similar service
                response = await client.get(
                    f"{self.base_url}/check",
                    params={
                        "domainAddress": domain,
                        "maxAgeInDays": "90"
                    },
                    headers={
                        "Key": self.api_key,
                        "Accept": "application/json"
                    },
                    timeout=10.0
                )

                if response.status_code == 200:
                    data = response.json()
                    return DomainReputationData(
                        domain=domain,
                        reputation_score=data.get("data", {}).get("abuseConfidenceScore", 0),
                        risk_level=self._calculate_risk_level(data.get("data", {}).get("abuseConfidenceScore", 0)),
                        categories=data.get("data", {}).get("categories", []),
                        last_seen=data.get("data", {}).get("lastReportedAt"),
                        threat_types=data.get("data", {}).get("reports", []),
                        tags=self._generate_tags(data.get("data", {}))
                    )
                else:
                    return None

        except Exception as e:
            print(f"Error fetching domain reputation: {e}")
            return None

    def _calculate_risk_level(self, score: int) -> str:
        """Calculate risk level based on reputation score"""
        if score >= 80:
            return "HIGH"
        elif score >= 50:
            return "MEDIUM"
        elif score >= 20:
            return "LOW"
        else:
            return "SAFE"

    def _generate_tags(self, data: dict) -> List[str]:
        """Generate tags based on domain data"""
        tags = []
        if data.get("abuseConfidenceScore", 0) > 50:
            tags.append("suspicious")
        if data.get("isPublic", False):
            tags.append("public")
        if data.get("isWhitelisted", False):
            tags.append("whitelisted")
        return tags

    def _get_mock_domain_reputation(self, domain: str) -> DomainReputationData:
        """Return mock domain reputation data for development/testing"""
        # Mock data based on domain characteristics
        if "malware" in domain or "phishing" in domain:
            return DomainReputationData(
                domain=domain,
                reputation_score=85,
                risk_level="HIGH",
                categories=["malware", "phishing"],
                last_seen="2024-01-15",
                threat_types=["malware_distribution", "phishing_attempts"],
                tags=["suspicious", "malicious"]
            )
        elif "google" in domain or "microsoft" in domain:
            return DomainReputationData(
                domain=domain,
                reputation_score=5,
                risk_level="SAFE",
                categories=["legitimate"],
                last_seen="2024-01-15",
                threat_types=[],
                tags=["trusted", "legitimate"]
            )
        else:
            return DomainReputationData(
                domain=domain,
                reputation_score=25,
                risk_level="LOW",
                categories=["unknown"],
                last_seen="2024-01-15",
                threat_types=[],
                tags=["unknown"]
            ) 