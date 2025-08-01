import httpx
import re
from typing import Optional
from ..core.models import WhoisData
from ..core.config import settings


class WhoisService:
    def __init__(self):
        self.base_url = "https://whois.whoisxmlapi.com/api/v1"
        self.api_key = settings.whois_api_key

    def extract_domain_from_email(self, email: str) -> str:
        """Extract domain from email address"""
        return email.split('@')[-1]

    async def get_whois_data(self, domain: str) -> Optional[WhoisData]:
        """Get WHOIS data for a domain"""
        if not self.api_key:
            # Fallback to a free WHOIS API or return mock data
            return self._get_mock_whois_data(domain)
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/whois",
                    params={
                        "apiKey": self.api_key,
                        "domainName": domain,
                        "outputFormat": "json"
                    },
                    timeout=10.0
                )
                
                if response.status_code == 200:
                    data = response.json()
                    return WhoisData(
                        domain=domain,
                        registrar=data.get("registrar", {}).get("name"),
                        creation_date=data.get("creationDate"),
                        expiration_date=data.get("expirationDate"),
                        updated_date=data.get("updatedDate"),
                        status=data.get("status"),
                        name_servers=data.get("nameServers"),
                        admin_email=data.get("administrativeContact", {}).get("email"),
                        tech_email=data.get("technicalContact", {}).get("email")
                    )
                else:
                    return None
                    
        except Exception as e:
            print(f"Error fetching WHOIS data: {e}")
            return None

    def _get_mock_whois_data(self, domain: str) -> WhoisData:
        """Return mock WHOIS data for development/testing"""
        return WhoisData(
            domain=domain,
            registrar="Mock Registrar Inc.",
            creation_date="2020-01-01",
            expiration_date="2025-01-01",
            updated_date="2023-01-01",
            status=["active"],
            name_servers=["ns1.example.com", "ns2.example.com"],
            admin_email="admin@" + domain,
            tech_email="tech@" + domain
        ) 