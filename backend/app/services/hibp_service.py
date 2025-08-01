import httpx
from typing import List, Optional
from ..core.models import BreachData
from ..core.config import settings


class HIBPService:
    def __init__(self):
        self.base_url = "https://haveibeenpwned.com/api/v3"
        self.headers = {
            "User-Agent": "InvestigatorDashboard/1.0",
            "hibp-api-key": settings.hibp_api_key
        } if settings.hibp_api_key else {
            "User-Agent": "InvestigatorDashboard/1.0"
        }

    async def get_breaches_for_email(self, email: str) -> Optional[List[BreachData]]:
        """Get breach data for an email address"""
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/breachedaccount/{email}",
                    headers=self.headers,
                    timeout=10.0
                )
                
                if response.status_code == 200:
                    breaches = response.json()
                    return [BreachData(**breach) for breach in breaches]
                elif response.status_code == 404:
                    return []
                else:
                    return None
                    
        except Exception as e:
            print(f"Error fetching HIBP data for email: {e}")
            return None

    async def get_breaches_for_phone(self, phone: str) -> Optional[List[BreachData]]:
        """Get breach data for a phone number"""
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/breachedaccount/{phone}",
                    headers=self.headers,
                    timeout=10.0
                )
                
                if response.status_code == 200:
                    breaches = response.json()
                    return [BreachData(**breach) for breach in breaches]
                elif response.status_code == 404:
                    return []
                else:
                    return None
                    
        except Exception as e:
            print(f"Error fetching HIBP data for phone: {e}")
            return None 