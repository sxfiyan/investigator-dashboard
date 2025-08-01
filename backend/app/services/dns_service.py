import httpx
import dns.resolver
import dns.reversename
from typing import Optional, List
from ..core.models import DNSData
from ..core.config import settings


class DNSService:
    def __init__(self):
        self.resolvers = [
            "8.8.8.8",  # Google DNS
            "1.1.1.1",  # Cloudflare DNS
            "208.67.222.222"  # OpenDNS
        ]

    def is_valid_domain(self, domain: str) -> bool:
        """Validate domain format"""
        import re
        pattern = r'^[a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?(\.[a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?)*$'
        return bool(re.match(pattern, domain))

    async def get_dns_data(self, domain: str) -> Optional[DNSData]:
        """Get comprehensive DNS records for a domain"""
        if not self.is_valid_domain(domain):
            return None

        try:
            # Create DNS resolver
            resolver = dns.resolver.Resolver()
            resolver.nameservers = self.resolvers
            resolver.timeout = 5
            resolver.lifetime = 10

            dns_data = DNSData(domain=domain)

            # Get A records
            try:
                a_records = resolver.resolve(domain, 'A')
                dns_data.a_records = [str(record) for record in a_records]
            except Exception:
                pass

            # Get MX records
            try:
                mx_records = resolver.resolve(domain, 'MX')
                dns_data.mx_records = [str(record.exchange) for record in mx_records]
            except Exception:
                pass

            # Get NS records
            try:
                ns_records = resolver.resolve(domain, 'NS')
                dns_data.ns_records = [str(record) for record in ns_records]
            except Exception:
                pass

            # Get TXT records
            try:
                txt_records = resolver.resolve(domain, 'TXT')
                dns_data.txt_records = [str(record).strip('"') for record in txt_records]
            except Exception:
                pass

            # Extract SPF, DKIM, and DMARC records
            dns_data.spf_record = self._extract_spf_record(dns_data.txt_records)
            dns_data.dkim_record = self._extract_dkim_record(dns_data.txt_records)
            dns_data.dmarc_record = await self._get_dmarc_record(domain)

            return dns_data

        except Exception as e:
            print(f"Error fetching DNS data: {e}")
            return None

    def _extract_spf_record(self, txt_records: List[str]) -> Optional[str]:
        """Extract SPF record from TXT records"""
        for record in txt_records:
            if record.startswith("v=spf1"):
                return record
        return None

    def _extract_dkim_record(self, txt_records: List[str]) -> Optional[str]:
        """Extract DKIM record from TXT records"""
        for record in txt_records:
            if "v=DKIM1" in record:
                return record
        return None

    async def _get_dmarc_record(self, domain: str) -> Optional[str]:
        """Get DMARC record for domain"""
        try:
            dmarc_domain = f"_dmarc.{domain}"
            resolver = dns.resolver.Resolver()
            resolver.nameservers = self.resolvers
            resolver.timeout = 5
            resolver.lifetime = 10

            txt_records = resolver.resolve(dmarc_domain, 'TXT')
            for record in txt_records:
                record_str = str(record).strip('"')
                if record_str.startswith("v=DMARC1"):
                    return record_str
        except Exception:
            pass
        return None

    def _get_mock_dns_data(self, domain: str) -> DNSData:
        """Return mock DNS data for development/testing"""
        if "google" in domain:
            return DNSData(
                domain=domain,
                a_records=["142.250.191.78", "142.250.191.110"],
                mx_records=["aspmx.l.google.com", "alt1.aspmx.l.google.com"],
                txt_records=[
                    "v=spf1 include:_spf.google.com ~all",
                    "google-site-verification=abc123",
                    "v=DKIM1; k=rsa; p=MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQC..."
                ],
                ns_records=["ns1.google.com", "ns2.google.com"],
                spf_record="v=spf1 include:_spf.google.com ~all",
                dkim_record="v=DKIM1; k=rsa; p=MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQC...",
                dmarc_record="v=DMARC1; p=quarantine; rua=mailto:dmarc@google.com"
            )
        else:
            return DNSData(
                domain=domain,
                a_records=["192.168.1.1"],
                mx_records=["mail.example.com"],
                txt_records=["v=spf1 include:example.com ~all"],
                ns_records=["ns1.example.com", "ns2.example.com"],
                spf_record="v=spf1 include:example.com ~all",
                dkim_record=None,
                dmarc_record=None
            ) 