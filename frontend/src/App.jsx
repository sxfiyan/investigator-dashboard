import { useState } from 'react'
import './App.css'
import InvestigationForm from './components/InvestigationForm'
import ResultsDisplay from './components/ResultsDisplay'

function App() {
  const [results, setResults] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const handleInvestigation = async (queryType, queryValue) => {
    setLoading(true)
    setError(null)
    setResults(null)

    try {
      const response = await fetch('http://localhost:8000/api/investigate', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          query_type: queryType,
          query_value: queryValue
        })
      })

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`)
      }

      const data = await response.json()
      setResults(data)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app">
      <header className="app-header">
        <h1>🔍 Investigator Dashboard</h1>
        <p>OSINT Investigation Tool</p>
      </header>
      
      <main className="app-main">
        <InvestigationForm onInvestigate={handleInvestigation} />
        
        {loading && (
          <div className="loading-container">
            <div className="loading-spinner"></div>
            <p>Investigating...</p>
          </div>
        )}
        
        {error && (
          <div className="error-message">
            <p>Error: {error}</p>
          </div>
        )}
        
        {results && !loading && (
          <ResultsDisplay results={results} />
        )}
      </main>
    </div>
  )
}

export default App
