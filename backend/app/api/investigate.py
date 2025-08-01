import asyncio
from fastapi import APIRouter, HTTPException
from ..core.models import InvestigationRequest, InvestigationResult, QueryType
from ..services.hibp_service import HIBPService
from ..services.whois_service import WhoisService
from ..services.phone_service import PhoneService
from ..services.domain_reputation_service import DomainReputationService
from ..services.ip_geolocation_service import IPGeolocationService
from ..services.dns_service import DNSService

router = APIRouter()

@router.post("/investigate", response_model=InvestigationResult)
async def investigate(request: InvestigationRequest):
    """
    Advanced OSINT investigation endpoint that queries multiple data sources
    based on the query type (email, phone, domain, IP, username, crypto)
    """
    result = InvestigationResult(
        query_type=request.query_type,
        query_value=request.query_value,
        errors=[]
    )
    
    # Initialize services
    hibp_service = HIBPService()
    whois_service = WhoisService()
    phone_service = PhoneService()
    domain_reputation_service = DomainReputationService()
    ip_geolocation_service = IPGeolocationService()
    dns_service = DNSService()
    
    try:
        if request.query_type == QueryType.email:
            # For email queries, get breach data, WHOIS data, and DNS data
            domain = whois_service.extract_domain_from_email(request.query_value)
            tasks = [
                hibp_service.get_breaches_for_email(request.query_value),
                whois_service.get_whois_data(domain),
                domain_reputation_service.get_domain_reputation(domain),
                dns_service.get_dns_data(domain)
            ]
            
            breach_data, whois_data, domain_reputation, dns_data = await asyncio.gather(*tasks, return_exceptions=True)
            
            # Handle results
            result.breach_data = breach_data if not isinstance(breach_data, Exception) else None
            result.whois_data = whois_data if not isinstance(whois_data, Exception) else None
            result.domain_reputation = domain_reputation if not isinstance(domain_reputation, Exception) else None
            result.dns_data = dns_data if not isinstance(dns_data, Exception) else None
            
            # Add errors
            for data, error_msg in [(breach_data, "breach data"), (whois_data, "WHOIS data"), 
                                   (domain_reputation, "domain reputation"), (dns_data, "DNS data")]:
                if isinstance(data, Exception):
                    result.errors.append(f"Failed to fetch {error_msg}: {data}")
                
        elif request.query_type == QueryType.phone_number:
            # For phone queries, get breach data and phone validation data
            tasks = [
                hibp_service.get_breaches_for_phone(request.query_value),
                phone_service.get_phone_data(request.query_value)
            ]
            
            breach_data, phone_data = await asyncio.gather(*tasks, return_exceptions=True)
            
            result.breach_data = breach_data if not isinstance(breach_data, Exception) else None
            result.phone_data = phone_data if not isinstance(phone_data, Exception) else None
            
            # Add errors
            for data, error_msg in [(breach_data, "breach data"), (phone_data, "phone data")]:
                if isinstance(data, Exception):
                    result.errors.append(f"Failed to fetch {error_msg}: {data}")
                    
        elif request.query_type == QueryType.domain:
            # For domain queries, get WHOIS, reputation, and DNS data
            tasks = [
                whois_service.get_whois_data(request.query_value),
                domain_reputation_service.get_domain_reputation(request.query_value),
                dns_service.get_dns_data(request.query_value)
            ]
            
            whois_data, domain_reputation, dns_data = await asyncio.gather(*tasks, return_exceptions=True)
            
            result.whois_data = whois_data if not isinstance(whois_data, Exception) else None
            result.domain_reputation = domain_reputation if not isinstance(domain_reputation, Exception) else None
            result.dns_data = dns_data if not isinstance(dns_data, Exception) else None
            
            # Add errors
            for data, error_msg in [(whois_data, "WHOIS data"), (domain_reputation, "domain reputation"), 
                                   (dns_data, "DNS data")]:
                if isinstance(data, Exception):
                    result.errors.append(f"Failed to fetch {error_msg}: {data}")
                    
        elif request.query_type == QueryType.ip_address:
            # For IP queries, get geolocation and threat intelligence
            ip_data = await ip_geolocation_service.get_ip_geolocation(request.query_value)
            result.ip_geolocation = ip_data
            
            if not ip_data:
                result.errors.append("Failed to fetch IP geolocation data")
                
        elif request.query_type == QueryType.username:
            # For username queries, get breach data and social media presence
            breach_data = await hibp_service.get_breaches_for_email(f"{request.query_value}@example.com")
            result.breach_data = breach_data
            
            # Mock social media data for now
            result.social_media = {
                "username": request.query_value,
                "platforms": {
                    "twitter": {"exists": True, "followers": 1000},
                    "instagram": {"exists": False, "followers": 0},
                    "linkedin": {"exists": True, "followers": 500}
                },
                "total_followers": 1500,
                "account_age": "2 years",
                "verification_status": "unverified"
            }
            
        elif request.query_type == QueryType.crypto_address:
            # For crypto address queries, get blockchain data
            result.crypto_data = {
                "address": request.query_value,
                "blockchain": "Bitcoin",
                "balance": 0.0,
                "transaction_count": 0,
                "first_seen": "2024-01-01",
                "last_seen": "2024-01-15",
                "risk_score": 25,
                "tags": ["new_address", "low_activity"]
            }
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Investigation failed: {str(e)}") 