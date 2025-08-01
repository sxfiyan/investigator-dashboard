import httpx
import re
from typing import Optional, Dict, Any
from ..core.models import IPGeolocationData
from ..core.config import settings


class IPGeolocationService:
    def __init__(self):
        self.base_url = "http://ip-api.com/json"
        self.threat_intel_url = "https://api.abuseipdb.com/api/v2"

    def is_valid_ip(self, ip: str) -> bool:
        """Validate IP address format"""
        # Simple IPv4 validation
        pattern = r'^(\d{1,3}\.){3}\d{1,3}$'
        if not re.match(pattern, ip):
            return False
        
        # Check each octet
        octets = ip.split('.')
        for octet in octets:
            if not 0 <= int(octet) <= 255:
                return False
        return True

    async def get_ip_geolocation(self, ip: str) -> Optional[IPGeolocationData]:
        """Get IP geolocation and threat intelligence"""
        if not self.is_valid_ip(ip):
            return None

        try:
            async with httpx.AsyncClient() as client:
                # Get basic geolocation data
                response = await client.get(
                    f"{self.base_url}/{ip}",
                    timeout=10.0
                )

                if response.status_code == 200:
                    data = response.json()
                    
                    # Get threat intelligence if API key is available
                    threat_intel = None
                    if settings.abuseipdb_api_key:
                        threat_intel = await self._get_threat_intelligence(ip, client)

                    return IPGeolocationData(
                        ip=ip,
                        country=data.get("country"),
                        region=data.get("regionName"),
                        city=data.get("city"),
                        latitude=data.get("lat"),
                        longitude=data.get("lon"),
                        isp=data.get("isp"),
                        org=data.get("org"),
                        timezone=data.get("timezone"),
                        threat_intel=threat_intel
                    )
                else:
                    return None

        except Exception as e:
            print(f"Error fetching IP geolocation: {e}")
            return None

    async def _get_threat_intelligence(self, ip: str, client: httpx.AsyncClient) -> Optional[Dict[str, Any]]:
        """Get threat intelligence for IP address"""
        try:
            response = await client.get(
                f"{self.threat_intel_url}/check",
                params={
                    "ipAddress": ip,
                    "maxAgeInDays": "90"
                },
                headers={
                    "Key": settings.abuseipdb_api_key,
                    "Accept": "application/json"
                },
                timeout=10.0
            )

            if response.status_code == 200:
                data = response.json()
                return {
                    "abuse_confidence_score": data.get("data", {}).get("abuseConfidenceScore", 0),
                    "country_code": data.get("data", {}).get("countryCode"),
                    "usage_type": data.get("data", {}).get("usageType"),
                    "is_public": data.get("data", {}).get("isPublic", False),
                    "is_whitelisted": data.get("data", {}).get("isWhitelisted", False),
                    "last_seen": data.get("data", {}).get("lastReportedAt")
                }
            else:
                return None

        except Exception as e:
            print(f"Error fetching threat intelligence: {e}")
            return None

    def _get_mock_ip_data(self, ip: str) -> IPGeolocationData:
        """Return mock IP geolocation data for development/testing"""
        # Mock data based on IP characteristics
        if ip.startswith("8.8.8"):
            return IPGeolocationData(
                ip=ip,
                country="United States",
                region="California",
                city="Mountain View",
                latitude=37.4056,
                longitude=-122.0775,
                isp="Google LLC",
                org="Google Public DNS",
                timezone="America/Los_Angeles",
                threat_intel={
                    "abuse_confidence_score": 0,
                    "country_code": "US",
                    "usage_type": "ISP",
                    "is_public": True,
                    "is_whitelisted": True,
                    "last_seen": None
                }
            )
        elif ip.startswith("192.168"):
            return IPGeolocationData(
                ip=ip,
                country="Private Network",
                region="Local",
                city="Private",
                latitude=None,
                longitude=None,
                isp="Private Network",
                org="RFC 1918",
                timezone=None,
                threat_intel=None
            )
        else:
            return IPGeolocationData(
                ip=ip,
                country="Unknown",
                region="Unknown",
                city="Unknown",
                latitude=0.0,
                longitude=0.0,
                isp="Unknown",
                org="Unknown",
                timezone="UTC",
                threat_intel={
                    "abuse_confidence_score": 25,
                    "country_code": "XX",
                    "usage_type": "Unknown",
                    "is_public": True,
                    "is_whitelisted": False,
                    "last_seen": "2024-01-15"
                }
            ) 