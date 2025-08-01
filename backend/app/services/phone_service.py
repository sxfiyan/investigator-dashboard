import httpx
import re
from typing import Optional
from ..core.models import PhoneData
from ..core.config import settings


class PhoneService:
    def __init__(self):
        self.base_url = "http://apilayer.net/api/validate"
        self.api_key = settings.phone_api_key

    def clean_phone_number(self, phone: str) -> str:
        """Clean and format phone number"""
        # Remove all non-digit characters except +
        cleaned = re.sub(r'[^\d+]', '', phone)
        # Ensure it starts with + if it's an international number
        if not cleaned.startswith('+') and len(cleaned) > 10:
            cleaned = '+' + cleaned
        return cleaned

    async def get_phone_data(self, phone: str) -> Optional[PhoneData]:
        """Get phone number validation and carrier data"""
        cleaned_phone = self.clean_phone_number(phone)
        
        if not self.api_key:
            # Return mock data for development/testing
            return self._get_mock_phone_data(cleaned_phone)
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    self.base_url,
                    params={
                        "access_key": self.api_key,
                        "number": cleaned_phone,
                        "format": 1
                    },
                    timeout=10.0
                )
                
                if response.status_code == 200:
                    data = response.json()
                    if data.get("valid"):
                        return PhoneData(
                            number=cleaned_phone,
                            country_code=data.get("country_code"),
                            country_name=data.get("country_name"),
                            carrier=data.get("carrier"),
                            line_type=data.get("line_type"),
                            is_valid=True,
                            location=f"{data.get('location', '')}, {data.get('country_name', '')}".strip(", ")
                        )
                    else:
                        return PhoneData(
                            number=cleaned_phone,
                            is_valid=False
                        )
                else:
                    return None
                    
        except Exception as e:
            print(f"Error fetching phone data: {e}")
            return None

    def _get_mock_phone_data(self, phone: str) -> PhoneData:
        """Return mock phone data for development/testing"""
        # Mock data for Indian numbers
        if phone.startswith('+91'):
            return PhoneData(
                number=phone,
                country_code="91",
                country_name="India",
                carrier="Reliance Jio",
                line_type="mobile",
                is_valid=True,
                location="Mumbai, Maharashtra"
            )
        # Mock data for US numbers
        elif phone.startswith('+1'):
            return PhoneData(
                number=phone,
                country_code="1",
                country_name="United States",
                carrier="Verizon Wireless",
                line_type="mobile",
                is_valid=True,
                location="New York, NY"
            )
        else:
            return PhoneData(
                number=phone,
                is_valid=False
            ) 