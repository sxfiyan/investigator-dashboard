import { useState } from 'react'
import { Search, Mail, Phone, Globe, MapPin, User, Bitcoin } from 'lucide-react'

const InvestigationForm = ({ onInvestigate }) => {
  const [queryType, setQueryType] = useState('email')
  const [queryValue, setQueryValue] = useState('')
  const [isValid, setIsValid] = useState(false)

  const validateInput = (type, value) => {
    if (!value.trim()) {
      setIsValid(false)
      return
    }

    if (type === 'email') {
      const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
      setIsValid(emailRegex.test(value))
    } else if (type === 'phone_number') {
      const phoneRegex = /^[\+]?[1-9][\d]{0,15}$/
      setIsValid(phoneRegex.test(value.replace(/[\s\-\(\)]/g, '')))
    } else if (type === 'domain') {
      const domainRegex = /^[a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?(\.[a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?)*$/
      setIsValid(domainRegex.test(value))
    } else if (type === 'ip_address') {
      const ipRegex = /^(\d{1,3}\.){3}\d{1,3}$/
      if (!ipRegex.test(value)) {
        setIsValid(false)
        return
      }
      const octets = value.split('.')
      setIsValid(octets.every(octet => 0 <= parseInt(octet) <= 255))
    } else if (type === 'username') {
      const usernameRegex = /^[a-zA-Z0-9_]{3,20}$/
      setIsValid(usernameRegex.test(value))
    } else if (type === 'crypto_address') {
      // Basic crypto address validation (supports multiple formats)
      const cryptoRegex = /^[13][a-km-zA-HJ-NP-Z1-9]{25,34}$|^0x[a-fA-F0-9]{40}$|^[LM3][a-km-zA-HJ-NP-Z1-9]{26,33}$/
      setIsValid(cryptoRegex.test(value))
    }
  }

  const handleQueryTypeChange = (type) => {
    setQueryType(type)
    validateInput(type, queryValue)
  }

  const handleQueryValueChange = (value) => {
    setQueryValue(value)
    validateInput(queryType, value)
  }

  const handleSubmit = (e) => {
    e.preventDefault()
    if (isValid) {
      onInvestigate(queryType, queryValue.trim())
    }
  }

  const getPlaceholder = (type) => {
    switch (type) {
      case 'email':
        return 'Enter email address (e.g., user@example.com)'
      case 'phone_number':
        return 'Enter phone number (e.g., +919876543210)'
      case 'domain':
        return 'Enter domain name (e.g., google.com)'
      case 'ip_address':
        return 'Enter IP address (e.g., 8.8.8.8)'
      case 'username':
        return 'Enter username (e.g., john_doe)'
      case 'crypto_address':
        return 'Enter crypto address (e.g., 1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa)'
      default:
        return 'Enter query value'
    }
  }

  const getIcon = (type) => {
    switch (type) {
      case 'email':
        return <Mail size={16} />
      case 'phone_number':
        return <Phone size={16} />
      case 'domain':
        return <Globe size={16} />
      case 'ip_address':
        return <MapPin size={16} />
      case 'username':
        return <User size={16} />
      case 'crypto_address':
        return <Bitcoin size={16} />
      default:
        return <Search size={16} />
    }
  }

  const getLabel = (type) => {
    switch (type) {
      case 'email':
        return 'Email Address'
      case 'phone_number':
        return 'Phone Number'
      case 'domain':
        return 'Domain Name'
      case 'ip_address':
        return 'IP Address'
      case 'username':
        return 'Username'
      case 'crypto_address':
        return 'Cryptocurrency Address'
      default:
        return 'Query Value'
    }
  }

  return (
    <div className="investigation-form">
      <form onSubmit={handleSubmit}>
        <div className="form-header">
          <h2>Advanced OSINT Investigation</h2>
          <p>Investigate emails, domains, IPs, usernames, and more</p>
        </div>

        <div className="form-controls">
          <div className="query-type-selector">
            <label>Query Type:</label>
            <div className="type-buttons">
              <button
                type="button"
                className={`type-btn ${queryType === 'email' ? 'active' : ''}`}
                onClick={() => handleQueryTypeChange('email')}
              >
                <Mail size={16} />
                Email
              </button>
              <button
                type="button"
                className={`type-btn ${queryType === 'phone_number' ? 'active' : ''}`}
                onClick={() => handleQueryTypeChange('phone_number')}
              >
                <Phone size={16} />
                Phone
              </button>
              <button
                type="button"
                className={`type-btn ${queryType === 'domain' ? 'active' : ''}`}
                onClick={() => handleQueryTypeChange('domain')}
              >
                <Globe size={16} />
                Domain
              </button>
              <button
                type="button"
                className={`type-btn ${queryType === 'ip_address' ? 'active' : ''}`}
                onClick={() => handleQueryTypeChange('ip_address')}
              >
                <MapPin size={16} />
                IP Address
              </button>
              <button
                type="button"
                className={`type-btn ${queryType === 'username' ? 'active' : ''}`}
                onClick={() => handleQueryTypeChange('username')}
              >
                <User size={16} />
                Username
              </button>
              <button
                type="button"
                className={`type-btn ${queryType === 'crypto_address' ? 'active' : ''}`}
                onClick={() => handleQueryTypeChange('crypto_address')}
              >
                <Bitcoin size={16} />
                Crypto
              </button>
            </div>
          </div>

          <div className="query-input">
            <label htmlFor="queryValue">
              {getLabel(queryType)}:
            </label>
            <div className="input-wrapper">
              <input
                id="queryValue"
                type="text"
                value={queryValue}
                onChange={(e) => handleQueryValueChange(e.target.value)}
                placeholder={getPlaceholder(queryType)}
                className={isValid ? 'valid' : queryValue ? 'invalid' : ''}
              />
            </div>
          </div>

          <button
            type="submit"
            className="investigate-btn"
            disabled={!isValid}
          >
            <Search size={16} />
            Investigate
          </button>
        </div>
      </form>
    </div>
  )
}

export default InvestigationForm 