from typing import List, Optional, Dict, Any
from pydantic import BaseModel, EmailStr, HttpUrl
from enum import Enum


class QueryType(str, Enum):
    email = "email"
    phone_number = "phone_number"
    domain = "domain"
    ip_address = "ip_address"
    username = "username"
    crypto_address = "crypto_address"


class InvestigationRequest(BaseModel):
    query_type: QueryType
    query_value: str


class BreachData(BaseModel):
    name: str
    title: str
    domain: str
    breach_date: str
    added_date: str
    modified_date: str
    pwn_count: int
    description: str
    data_classes: List[str]
    is_verified: bool
    is_fabricated: bool
    is_sensitive: bool
    is_retired: bool
    is_spam_list: bool
    logo_path: str


class WhoisData(BaseModel):
    domain: str
    registrar: Optional[str] = None
    creation_date: Optional[str] = None
    expiration_date: Optional[str] = None
    updated_date: Optional[str] = None
    status: Optional[List[str]] = None
    name_servers: Optional[List[str]] = None
    admin_email: Optional[str] = None
    tech_email: Optional[str] = None


class PhoneData(BaseModel):
    number: str
    country_code: Optional[str] = None
    country_name: Optional[str] = None
    carrier: Optional[str] = None
    line_type: Optional[str] = None
    is_valid: bool
    location: Optional[str] = None


class DomainReputationData(BaseModel):
    domain: str
    reputation_score: Optional[int] = None
    risk_level: Optional[str] = None
    categories: List[str] = []
    last_seen: Optional[str] = None
    threat_types: List[str] = []
    tags: List[str] = []


class IPGeolocationData(BaseModel):
    ip: str
    country: Optional[str] = None
    region: Optional[str] = None
    city: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    isp: Optional[str] = None
    org: Optional[str] = None
    timezone: Optional[str] = None
    threat_intel: Optional[Dict[str, Any]] = None


class SocialMediaData(BaseModel):
    username: str
    platforms: Dict[str, Dict[str, Any]] = {}
    total_followers: Optional[int] = None
    account_age: Optional[str] = None
    verification_status: Optional[str] = None


class CryptoAddressData(BaseModel):
    address: str
    blockchain: Optional[str] = None
    balance: Optional[float] = None
    transaction_count: Optional[int] = None
    first_seen: Optional[str] = None
    last_seen: Optional[str] = None
    risk_score: Optional[int] = None
    tags: List[str] = []


class DNSData(BaseModel):
    domain: str
    a_records: List[str] = []
    mx_records: List[str] = []
    txt_records: List[str] = []
    ns_records: List[str] = []
    spf_record: Optional[str] = None
    dkim_record: Optional[str] = None
    dmarc_record: Optional[str] = None


class InvestigationResult(BaseModel):
    query_type: QueryType
    query_value: str
    breach_data: Optional[List[BreachData]] = None
    whois_data: Optional[WhoisData] = None
    phone_data: Optional[PhoneData] = None
    domain_reputation: Optional[DomainReputationData] = None
    ip_geolocation: Optional[IPGeolocationData] = None
    social_media: Optional[SocialMediaData] = None
    crypto_data: Optional[CryptoAddressData] = None
    dns_data: Optional[DNSData] = None
    errors: List[str] = [] 