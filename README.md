# 🔍 Advanced OSINT Investigator Dashboard v1.0

A comprehensive OSINT (Open Source Intelligence) dashboard that automatically queries multiple data sources for various types of digital footprints, presenting results in a clean, modular format.

## 🎯 Project Overview

This advanced OSINT tool validates the hypothesis that a unified dashboard automatically querying multiple data sources and presenting results in a clean, modular format is a significant time-saver for investigators, security researchers, and threat intelligence analysts.

## 🏗️ Architecture

- **Backend**: FastAPI (Python) with async API calls
- **Frontend**: React with Vite for fast development
- **APIs**: HIBP, WHOIS, Phone validation, AbuseIPDB, VirusTotal, DNS lookups

## 🚀 Advanced Features

### 🔍 **Multi-Source Investigation Types**

1. **Email Addresses**
   - Breach data (HaveIBeenPwned)
   - WHOIS domain registration
   - Domain reputation analysis
   - DNS records and email security (SPF, DKIM, DMARC)

2. **Phone Numbers**
   - Breach data
   - Carrier and location information
   - Line type validation
   - Country/region detection

3. **Domain Names**
   - WHOIS registration data
   - Domain reputation and threat intelligence
   - Comprehensive DNS analysis
   - Email security records

4. **IP Addresses**
   - Geolocation data
   - ISP and organization information
   - Threat intelligence scoring
   - Abuse confidence analysis

5. **Usernames**
   - Breach data correlation
   - Social media presence analysis
   - Cross-platform verification
   - Account age and follower metrics

6. **Cryptocurrency Addresses**
   - Blockchain analysis
   - Transaction history
   - Risk scoring
   - Address tagging

### 🛡️ **Security & Threat Intelligence**

- **Domain Reputation**: Risk scoring and categorization
- **IP Threat Analysis**: Abuse confidence scoring
- **DNS Security**: SPF, DKIM, DMARC validation
- **Breach Correlation**: Cross-reference with known breaches
- **Geolocation Intelligence**: Location-based threat assessment

### 📊 **Data Visualization**

- **Risk Level Indicators**: Color-coded threat levels
- **Interactive Cards**: Modular result display
- **Real-time Validation**: Input validation with visual feedback
- **Loading States**: Skeleton loaders during investigation
- **Error Handling**: Graceful error display and recovery

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create environment file:
```bash
cp env.example .env
# Edit .env with your API keys
```

5. Run the backend:
```bash
python run.py
```

The backend will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Run the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:5173`

## 🔧 Configuration

### API Keys

Create a `.env` file in the backend directory with your API keys:

```env
# API Keys for external services
HIBP_API_KEY=your_hibp_api_key_here
WHOIS_API_KEY=your_whois_api_key_here
PHONE_API_KEY=your_phone_api_key_here
ABUSEIPDB_API_KEY=your_abuseipdb_api_key_here
VIRUSTOTAL_API_KEY=your_virustotal_api_key_here
SHODAN_API_KEY=your_shodan_api_key_here

# Server configuration
HOST=0.0.0.0
PORT=8000
DEBUG=True
```

### API Services

- **HIBP (HaveIBeenPwned)**: Free tier available, API key recommended
- **WHOIS**: Commercial service (WHOIS XML API)
- **Phone Validation**: Commercial service (NumVerify)
- **AbuseIPDB**: Free tier available for IP reputation
- **VirusTotal**: Free tier available for threat intelligence
- **DNS Lookups**: Real-time DNS record analysis

## 🧪 Testing

### Test Cases

**Test Case 1: Email Investigation**
- Input: `user@google.com`
- Expected: Breach data + WHOIS + Domain reputation + DNS records

**Test Case 2: Domain Investigation**
- Input: `google.com`
- Expected: WHOIS + Reputation + DNS analysis + Email security

**Test Case 3: IP Investigation**
- Input: `8.8.8.8`
- Expected: Geolocation + ISP + Threat intelligence

**Test Case 4: Username Investigation**
- Input: `john_doe`
- Expected: Breach correlation + Social media presence

**Test Case 5: Performance**
- Complete dashboard rendering in under 15 seconds

## 📁 Project Structure

```
investigator-dashboard/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── investigate.py
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   └── models.py
│   │   ├── services/
│   │   │   ├── hibp_service.py
│   │   │   ├── whois_service.py
│   │   │   ├── phone_service.py
│   │   │   ├── domain_reputation_service.py
│   │   │   ├── ip_geolocation_service.py
│   │   │   └── dns_service.py
│   │   └── main.py
│   ├── requirements.txt
│   ├── run.py
│   └── env.example
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── InvestigationForm.jsx
│   │   │   └── ResultsDisplay.jsx
│   │   ├── App.jsx
│   │   └── App.css
│   ├── package.json
│   └── vite.config.js
└── README.md
```

## 🔌 API Endpoints

### POST /api/investigate

Request body:
```json
{
  "query_type": "domain",
  "query_value": "google.com"
}
```

Response:
```json
{
  "query_type": "domain",
  "query_value": "google.com",
  "whois_data": {...},
  "domain_reputation": {...},
  "dns_data": {...},
  "errors": []
}
```

## 🎨 Features

- **Multi-Source Investigation**: 6 different query types
- **Real-time Threat Intelligence**: Domain and IP reputation
- **DNS Security Analysis**: SPF, DKIM, DMARC validation
- **Geolocation Intelligence**: IP-based location and threat data
- **Social Media Correlation**: Username presence across platforms
- **Cryptocurrency Analysis**: Blockchain address investigation
- **Responsive Design**: Works on desktop and mobile
- **Real-time Validation**: Input validation with visual feedback
- **Loading States**: Skeleton loaders during API calls
- **Error Handling**: Graceful error display
- **Async Processing**: Parallel API calls for fast response
- **Modern UI**: Beautiful gradient design with smooth animations

## 🚫 Scope Constraints

- ❌ No social media platform integration (API limitations)
- ❌ No web scraping (respects robots.txt)
- ❌ No user accounts or login
- ❌ No report saving functionality
- ❌ No real-time monitoring

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is for educational and research purposes.

## 🔗 Live Demo

[Deployment URL will be added here]

---

Built with ❤️ for OSINT investigators, security researchers, and threat intelligence analysts 