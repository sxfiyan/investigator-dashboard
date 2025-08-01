import { Shield, Globe, Phone, AlertTriangle, CheckCircle, XCircle, MapPin, User, Bitcoin, Database, Activity } from 'lucide-react'

const ResultsDisplay = ({ results }) => {
  const formatDate = (dateString) => {
    if (!dateString) return 'N/A'
    return new Date(dateString).toLocaleDateString()
  }

  const getStatusIcon = (isValid) => {
    return isValid ? <CheckCircle size={16} className="success" /> : <XCircle size={16} className="error" />
  }

  const getRiskLevelColor = (riskLevel) => {
    switch (riskLevel?.toUpperCase()) {
      case 'HIGH': return 'error'
      case 'MEDIUM': return 'warning'
      case 'LOW': return 'info'
      case 'SAFE': return 'success'
      default: return 'info'
    }
  }

  return (
    <div className="results-display">
      <div className="results-header">
        <h2>Advanced OSINT Results</h2>
        <p>Query: {results.query_value} ({results.query_type})</p>
      </div>

      {results.errors && results.errors.length > 0 && (
        <div className="errors-section">
          <h3>Errors</h3>
          {results.errors.map((error, index) => (
            <div key={index} className="error-item">
              <AlertTriangle size={16} />
              <span>{error}</span>
            </div>
          ))}
        </div>
      )}

      <div className="results-grid">
        {/* Breach Data Card */}
        <div className="result-card">
          <div className="card-header">
            <Shield size={20} />
            <h3>Breach Data</h3>
          </div>
          <div className="card-content">
            {results.breach_data && results.breach_data.length > 0 ? (
              <div className="breach-list">
                {results.breach_data.map((breach, index) => (
                  <div key={index} className="breach-item">
                    <h4>{breach.name}</h4>
                    <p><strong>Domain:</strong> {breach.domain}</p>
                    <p><strong>Breach Date:</strong> {formatDate(breach.breach_date)}</p>
                    <p><strong>Pwn Count:</strong> {breach.pwn_count.toLocaleString()}</p>
                    <p><strong>Description:</strong> {breach.description}</p>
                    <div className="data-classes">
                      <strong>Data Classes:</strong>
                      <div className="tags">
                        {breach.data_classes.map((cls, idx) => (
                          <span key={idx} className="tag">{cls}</span>
                        ))}
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            ) : (
              <p className="no-data">No breach data found</p>
            )}
          </div>
        </div>

        {/* WHOIS Data Card */}
        {results.whois_data && (
          <div className="result-card">
            <div className="card-header">
              <Globe size={20} />
              <h3>WHOIS Data</h3>
            </div>
            <div className="card-content">
              <div className="whois-data">
                <p><strong>Domain:</strong> {results.whois_data.domain}</p>
                <p><strong>Registrar:</strong> {results.whois_data.registrar || 'N/A'}</p>
                <p><strong>Creation Date:</strong> {formatDate(results.whois_data.creation_date)}</p>
                <p><strong>Expiration Date:</strong> {formatDate(results.whois_data.expiration_date)}</p>
                <p><strong>Updated Date:</strong> {formatDate(results.whois_data.updated_date)}</p>
                {results.whois_data.admin_email && (
                  <p><strong>Admin Email:</strong> {results.whois_data.admin_email}</p>
                )}
                {results.whois_data.tech_email && (
                  <p><strong>Tech Email:</strong> {results.whois_data.tech_email}</p>
                )}
              </div>
            </div>
          </div>
        )}

        {/* Domain Reputation Card */}
        {results.domain_reputation && (
          <div className="result-card">
            <div className="card-header">
              <Activity size={20} />
              <h3>Domain Reputation</h3>
            </div>
            <div className="card-content">
              <div className="reputation-data">
                <div className={`risk-level ${getRiskLevelColor(results.domain_reputation.risk_level)}`}>
                  <strong>Risk Level:</strong> {results.domain_reputation.risk_level}
                </div>
                <p><strong>Reputation Score:</strong> {results.domain_reputation.reputation_score || 'N/A'}</p>
                <p><strong>Last Seen:</strong> {formatDate(results.domain_reputation.last_seen)}</p>
                {results.domain_reputation.categories.length > 0 && (
                  <div>
                    <strong>Categories:</strong>
                    <div className="tags">
                      {results.domain_reputation.categories.map((cat, idx) => (
                        <span key={idx} className="tag">{cat}</span>
                      ))}
                    </div>
                  </div>
                )}
                {results.domain_reputation.tags.length > 0 && (
                  <div>
                    <strong>Tags:</strong>
                    <div className="tags">
                      {results.domain_reputation.tags.map((tag, idx) => (
                        <span key={idx} className="tag">{tag}</span>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            </div>
          </div>
        )}

        {/* DNS Data Card */}
        {results.dns_data && (
          <div className="result-card">
            <div className="card-header">
              <Database size={20} />
              <h3>DNS Records</h3>
            </div>
            <div className="card-content">
              <div className="dns-data">
                <p><strong>Domain:</strong> {results.dns_data.domain}</p>
                
                {results.dns_data.a_records.length > 0 && (
                  <div>
                    <strong>A Records:</strong>
                    <div className="record-list">
                      {results.dns_data.a_records.map((record, idx) => (
                        <div key={idx} className="record-item">{record}</div>
                      ))}
                    </div>
                  </div>
                )}

                {results.dns_data.mx_records.length > 0 && (
                  <div>
                    <strong>MX Records:</strong>
                    <div className="record-list">
                      {results.dns_data.mx_records.map((record, idx) => (
                        <div key={idx} className="record-item">{record}</div>
                      ))}
                    </div>
                  </div>
                )}

                {results.dns_data.spf_record && (
                  <p><strong>SPF Record:</strong> {results.dns_data.spf_record}</p>
                )}

                {results.dns_data.dmarc_record && (
                  <p><strong>DMARC Record:</strong> {results.dns_data.dmarc_record}</p>
                )}
              </div>
            </div>
          </div>
        )}

        {/* Phone Data Card */}
        {results.phone_data && (
          <div className="result-card">
            <div className="card-header">
              <Phone size={20} />
              <h3>Phone Data</h3>
            </div>
            <div className="card-content">
              <div className="phone-data">
                <div className="phone-status">
                  {getStatusIcon(results.phone_data.is_valid)}
                  <span className={results.phone_data.is_valid ? 'valid' : 'invalid'}>
                    {results.phone_data.is_valid ? 'Valid' : 'Invalid'} Number
                  </span>
                </div>
                <p><strong>Number:</strong> {results.phone_data.number}</p>
                {results.phone_data.country_name && (
                  <p><strong>Country:</strong> {results.phone_data.country_name}</p>
                )}
                {results.phone_data.carrier && (
                  <p><strong>Carrier:</strong> {results.phone_data.carrier}</p>
                )}
                {results.phone_data.line_type && (
                  <p><strong>Line Type:</strong> {results.phone_data.line_type}</p>
                )}
                {results.phone_data.location && (
                  <p><strong>Location:</strong> {results.phone_data.location}</p>
                )}
              </div>
            </div>
          </div>
        )}

        {/* IP Geolocation Card */}
        {results.ip_geolocation && (
          <div className="result-card">
            <div className="card-header">
              <MapPin size={20} />
              <h3>IP Geolocation</h3>
            </div>
            <div className="card-content">
              <div className="ip-data">
                <p><strong>IP Address:</strong> {results.ip_geolocation.ip}</p>
                {results.ip_geolocation.country && (
                  <p><strong>Country:</strong> {results.ip_geolocation.country}</p>
                )}
                {results.ip_geolocation.region && (
                  <p><strong>Region:</strong> {results.ip_geolocation.region}</p>
                )}
                {results.ip_geolocation.city && (
                  <p><strong>City:</strong> {results.ip_geolocation.city}</p>
                )}
                {results.ip_geolocation.isp && (
                  <p><strong>ISP:</strong> {results.ip_geolocation.isp}</p>
                )}
                {results.ip_geolocation.org && (
                  <p><strong>Organization:</strong> {results.ip_geolocation.org}</p>
                )}
                {results.ip_geolocation.latitude && results.ip_geolocation.longitude && (
                  <p><strong>Coordinates:</strong> {results.ip_geolocation.latitude}, {results.ip_geolocation.longitude}</p>
                )}
                {results.ip_geolocation.threat_intel && (
                  <div className="threat-intel">
                    <strong>Threat Intelligence:</strong>
                    <p>Abuse Score: {results.ip_geolocation.threat_intel.abuse_confidence_score}%</p>
                    <p>Usage Type: {results.ip_geolocation.threat_intel.usage_type || 'Unknown'}</p>
                  </div>
                )}
              </div>
            </div>
          </div>
        )}

        {/* Social Media Card */}
        {results.social_media && (
          <div className="result-card">
            <div className="card-header">
              <User size={20} />
              <h3>Social Media</h3>
            </div>
            <div className="card-content">
              <div className="social-data">
                <p><strong>Username:</strong> {results.social_media.username}</p>
                <p><strong>Total Followers:</strong> {results.social_media.total_followers?.toLocaleString() || 'N/A'}</p>
                <p><strong>Account Age:</strong> {results.social_media.account_age || 'N/A'}</p>
                <p><strong>Verification:</strong> {results.social_media.verification_status || 'N/A'}</p>
                
                {results.social_media.platforms && (
                  <div>
                    <strong>Platforms:</strong>
                    {Object.entries(results.social_media.platforms).map(([platform, data]) => (
                      <div key={platform} className="platform-item">
                        <span className="platform-name">{platform}:</span>
                        <span className={data.exists ? 'exists' : 'not-exists'}>
                          {data.exists ? 'Found' : 'Not Found'}
                        </span>
                        {data.followers > 0 && (
                          <span className="followers">({data.followers} followers)</span>
                        )}
                      </div>
                    ))}
                  </div>
                )}
              </div>
            </div>
          </div>
        )}

        {/* Crypto Data Card */}
        {results.crypto_data && (
          <div className="result-card">
            <div className="card-header">
              <Bitcoin size={20} />
              <h3>Cryptocurrency</h3>
            </div>
            <div className="card-content">
              <div className="crypto-data">
                <p><strong>Address:</strong> {results.crypto_data.address}</p>
                <p><strong>Blockchain:</strong> {results.crypto_data.blockchain || 'N/A'}</p>
                <p><strong>Balance:</strong> {results.crypto_data.balance || '0'} BTC</p>
                <p><strong>Transactions:</strong> {results.crypto_data.transaction_count || '0'}</p>
                <p><strong>Risk Score:</strong> {results.crypto_data.risk_score || 'N/A'}</p>
                <p><strong>First Seen:</strong> {formatDate(results.crypto_data.first_seen)}</p>
                <p><strong>Last Seen:</strong> {formatDate(results.crypto_data.last_seen)}</p>
                
                {results.crypto_data.tags.length > 0 && (
                  <div>
                    <strong>Tags:</strong>
                    <div className="tags">
                      {results.crypto_data.tags.map((tag, idx) => (
                        <span key={idx} className="tag">{tag}</span>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  )
}

export default ResultsDisplay 