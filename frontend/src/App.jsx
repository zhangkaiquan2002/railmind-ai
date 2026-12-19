import { useCallback, useEffect, useState } from 'react'
import RailwayMap from './RailwayMap'
import './App.css'

function App() {
  const [statistics, setStatistics] = useState(null)
  const [systemMetrics, setSystemMetrics] = useState(null)
  const [monitoringLoading, setMonitoringLoading] = useState(false)
  const [monitoringError, setMonitoringError] = useState('')
  const [trains, setTrains] = useState([])
  const [alerts, setAlerts] = useState([])
  const [renfeAlerts, setRenfeAlerts] = useState([])
  const [renfeAnalytics, setRenfeAnalytics] = useState(null)
  const [analyticsFetchedAt, setAnalyticsFetchedAt] = useState('')
  const [analyticsLoading, setAnalyticsLoading] = useState(false)
  const [analyticsError, setAnalyticsError] = useState('')
  const [renfeAlertsFetchedAt, setRenfeAlertsFetchedAt] = useState('')
  const [renfeAlertsFeedTimestamp, setRenfeAlertsFeedTimestamp] = useState('')
  const [renfeLoading, setRenfeLoading] = useState(false)
  const [renfeError, setRenfeError] = useState('')
  const [renfeCancellations, setRenfeCancellations] = useState([])
  const [cancellationsFetchedAt, setCancellationsFetchedAt] = useState('')
  const [cancellationsFeedTimestamp, setCancellationsFeedTimestamp] = useState('')
  const [cancellationsLoading, setCancellationsLoading] = useState(false)
  const [cancellationsError, setCancellationsError] = useState('')
  const [anomalies, setAnomalies] = useState([])
  const [riskReports, setRiskReports] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [refreshing, setRefreshing] = useState(false)
  const [knowledgeQuestion, setKnowledgeQuestion] = useState('')
  const [knowledgeResults, setKnowledgeResults] = useState([])
  const [knowledgeLoading, setKnowledgeLoading] = useState(false)
  const [knowledgeError, setKnowledgeError] = useState('')
  const [searchedQuestion, setSearchedQuestion] = useState('')
  const [assistantQuestion, setAssistantQuestion] = useState('')
  const [assistantAnswer, setAssistantAnswer] = useState('')
  const [assistantSources, setAssistantSources] = useState([])
  const [assistantLoading, setAssistantLoading] = useState(false)
  const [assistantError, setAssistantError] = useState('')
  const [qualityReport, setQualityReport] = useState(null)
  const [qualityLoading, setQualityLoading] = useState(false)
  const [qualityError, setQualityError] = useState('')
  const loadDashboard = useCallback(async () => {
  try {
    setError('')

    

const [
  statsResponse,
  trainsResponse,
  alertsResponse,
  anomaliesResponse,
  riskResponse
] = await Promise.all([
  fetch('http://127.0.0.1:8000/statistics'),
  fetch('http://127.0.0.1:8000/trains'),
  fetch('http://127.0.0.1:8000/alerts'),
  fetch('http://127.0.0.1:8000/anomalies'),
  fetch('http://127.0.0.1:8000/risk-analysis')
])


if (
  !statsResponse.ok ||
  !trainsResponse.ok ||
  !alertsResponse.ok ||
  !anomaliesResponse.ok ||
  !riskResponse.ok
) {
  throw new Error('Failed to load railway data')
}


    const statsData = await statsResponse.json()
    const trainsData = await trainsResponse.json()
    const alertsData = await alertsResponse.json()
    const anomaliesData = await anomaliesResponse.json()
    const riskData = await riskResponse.json()
    setStatistics(statsData)
    setTrains(trainsData.trains)
    setAlerts(alertsData.alerts)
    setAnomalies(anomaliesData.anomalies)
    setRiskReports(riskData.risk_reports)
  } catch (err) {
    setError(err.message)
  } finally {
    setLoading(false)
  }
}, [])

useEffect(() => {
  // Load data immediately
  loadDashboard()

  // Automatically refresh every 30 seconds
  const intervalId = setInterval(() => {
    loadDashboard()
  }, 30000)

  // Clean up timer when component is removed
  return () => clearInterval(intervalId)
}, [loadDashboard])

const loadRenfeAlerts = useCallback(async () => {
  setRenfeLoading(true)
  setRenfeError('')

  try {
    const response = await fetch(
      'http://localhost:8000/renfe/alerts'
    )

    if (!response.ok) {
      throw new Error('Failed to load Renfe alerts')
    }

    const data = await response.json()
    setCancellationsFetchedAt(data.fetched_at || '')
setCancellationsFeedTimestamp(data.feed_timestamp || '')
setRenfeAlertsFetchedAt(data.fetched_at || '')
setRenfeAlertsFeedTimestamp(data.feed_timestamp || '')
    setRenfeAlerts(data.alerts || [])

  } catch (err) {
    setRenfeError(err.message)
  } finally {
    setRenfeLoading(false)
  }
}, [])
const loadRenfeAnalytics = useCallback(async () => {
  setAnalyticsLoading(true)
  setAnalyticsError('')

  try {
    const response = await fetch(
      'http://localhost:8000/renfe/analytics'
    )

    if (!response.ok) {
      throw new Error('Failed to load Renfe analytics.')
    }

    const data = await response.json()

    setRenfeAnalytics(data)
setAnalyticsFetchedAt(
  data.fetched_at || new Date().toISOString()
)
  } catch (error) {
    setAnalyticsError(error.message)
  } finally {
    setAnalyticsLoading(false)
  }
}, [])
const loadRenfeCancellations = useCallback(async () => {
  setCancellationsLoading(true)
  setCancellationsError('')

  try {
    const response = await fetch(
      'http://localhost:8000/renfe/trip-updates'
    )

    if (!response.ok) {
      throw new Error('Failed to load Renfe trip updates')
    }

    const data = await response.json()

    setRenfeCancellations(data.cancellations || [])

  } catch (err) {
    setCancellationsError(err.message)
  } finally {
    setCancellationsLoading(false)
  }
}, [])

const loadDataQuality = useCallback(async () => {
  setQualityLoading(true)
  setQualityError('')

  try {
    const response = await fetch(
      'http://localhost:8000/renfe/data-quality'
    )

    if (!response.ok) {
      throw new Error('Failed to load data quality report.')
    }

    const data = await response.json()

    setQualityReport(data)

  } catch (error) {
    setQualityError(error.message)
  } finally {
    setQualityLoading(false)
  }
}, [])
const loadSystemMetrics = useCallback(async () => {
  setMonitoringLoading(true)
  setMonitoringError('')

  try {
    const response = await fetch(
      'http://127.0.0.1:8000/monitoring'
    )

    if (!response.ok) {
      throw new Error('Failed to load system metrics.')
    }

    const data = await response.json()

    setSystemMetrics(data)

  } catch (error) {
    setMonitoringError(error.message)
  } finally {
    setMonitoringLoading(false)
  }
}, [])
useEffect(() => {
  loadRenfeAlerts()
  loadDataQuality()

  const intervalId = setInterval(() => {
  loadRenfeAlerts()
  loadDataQuality()
}, 30000)

  return () => clearInterval(intervalId)
}, [loadRenfeAlerts, loadDataQuality])
useEffect(() => {
  loadRenfeCancellations()

  const intervalId = setInterval(() => {
    loadRenfeCancellations()
  }, 30000)

  return () => clearInterval(intervalId)
}, [loadRenfeCancellations])
const handleAssistantAsk = async () => {
  if (!assistantQuestion.trim()) {
    setAssistantError('Please enter a question.')
    return
  }
useEffect(() => {
  loadSystemMetrics()

  const intervalId = setInterval(() => {
    loadSystemMetrics()
  }, 30000)

  return () => clearInterval(intervalId)
}, [loadSystemMetrics])
  setAssistantLoading(true)
  setAssistantError('')
  setAssistantAnswer('')
  setAssistantSources([])

  try {
    const response = await fetch(
      'http://127.0.0.1:8000/knowledge/ask',
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          question: assistantQuestion
        })
      }
    )

    if (!response.ok) {
      throw new Error(`Request failed: ${response.status}`)
    }

    const data = await response.json()

    setAssistantAnswer(data.answer || '')
    setAssistantSources(data.sources || [])
  } catch (error) {
    setAssistantError(
      'Unable to contact the AI assistant. Please check the backend services.'
    )
  } finally {
    setAssistantLoading(false)
  }
}

async function handleRefresh() {
  setRefreshing(true)
  await loadDashboard()
  setRefreshing(false)
}

async function handleKnowledgeSearch(event) {
  event.preventDefault()

  if (!knowledgeQuestion.trim()) {
    setKnowledgeError('Please enter a question.')
    return
  }

  setKnowledgeLoading(true)
  setKnowledgeError('')
  setKnowledgeResults([])

  try {
    const response = await fetch(
      'http://127.0.0.1:8000/knowledge/search',
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          question: knowledgeQuestion,
          top_k: 3
        })
      }
    )

    if (!response.ok) {
      throw new Error('Failed to search railway regulations.')
    }

    const data = await response.json()

    setKnowledgeResults(data.results)
    setSearchedQuestion(data.question)

  } catch (error) {
    setKnowledgeError(error.message)
  } finally {
    setKnowledgeLoading(false)
  }
}


  if (loading) {
    return <h2>Loading RailMind AI...</h2>
  }

  if (error) {
    return <h2>Connection error: {error}</h2>
  }

  return (
    <div className="app-layout">

      {/* Left Sidebar */}
      <aside className="sidebar">
        <div className="sidebar-brand">
          <div className="brand-icon">R</div>
          <div>
            <h2>RailMind AI</h2>
            <span>Railway Intelligence</span>
          </div>
        </div>

        <p className="nav-heading">MAIN MENU</p>

        <nav className="sidebar-nav">
          <a className="nav-link active" href="#dashboard">
            <span>▦</span>
            Dashboard
          </a>

          <a className="nav-link" href="#train-monitoring">
            <span>🚆</span>
            Trains
          </a>

          <a className="nav-link" href="#delay-alerts">
            <span>⚠</span>
            Alerts
            <span className="nav-count">{alerts.length}</span>
          </a>
        </nav>

        <div className="sidebar-bottom">
          <div className="sidebar-status"></div>
          <div>
            <strong>System Online</strong>
            <span>Demo environment</span>
          </div>
        </div>
      </aside>

      {/* Main Content */}
      <main className="main-content" id="dashboard">

        <header className="dashboard-header">
          <div>
            <h1>Dashboard</h1>
            <p>Intelligent Railway Monitoring System</p>
          </div>

          <div className="header-actions">
  <button
    className="refresh-button"
    onClick={handleRefresh}
    disabled={refreshing}
  >
    {refreshing ? 'Refreshing...' : '↻ Refresh Data'}
  </button>

  <span className="system-status">
    ● System Online
  </span>
</div>
        </header>

        <section className="statistics">
          <div className="stat-card">
            <h3>Total Trains</h3>
            <p>{statistics.total_trains}</p>
          </div>

          <div className="stat-card">
            <h3>On-time Trains</h3>
            <p>{statistics.on_time_trains}</p>
          </div>

          <div className="stat-card">
            <h3>Delayed Trains</h3>
            <p>{statistics.delayed_trains}</p>
          </div>

          <div className="stat-card">
            <h3>High Alerts</h3>
            <p>{statistics.high_alerts}</p>
          </div>
        </section>
<section className="panel" id="railway-map">
  <RailwayMap trains={trains} />
</section>
        <section className="panel" id="train-monitoring">
          <h2>Train Monitoring</h2>

          <table>
            <thead>
              <tr>
                <th>Train ID</th>
                <th>Departure</th>
                <th>Arrival</th>
                <th>Status</th>
                <th>Delay</th>
              </tr>
            </thead>

            <tbody>
              {trains.map((train) => (
                <tr key={train.train_id}>
                  <td>{train.train_id}</td>
                  <td>{train.departure_station}</td>
                  <td>{train.arrival_station}</td>
                  <td>
  <span className={`status-badge ${train.status}`}>
    {train.status === 'on_time' ? 'ON TIME' : 'DELAYED'}
  </span>
</td>

<td>
  <span className={train.delay_minutes > 0 ? 'delay-badge' : ''}>
    {train.delay_minutes} min
  </span>
</td>
                </tr>
              ))}
            </tbody>
          </table>
        </section>

        <section className="panel" id="delay-alerts">
          <h2>Delay Alerts</h2>

          {alerts.length === 0 ? (
            <p>No active alerts.</p>
          ) : (
            alerts.map((alert) => (
              <div className="alert-item" key={alert.train_id}>
                <strong>{alert.severity.toUpperCase()}</strong>
                <p>{alert.message}</p>
              </div>
            ))
          )}
        </section>

<section className="panel" id="renfe-analytics">
  <h2>Renfe Alert Analytics</h2>
<p>
  Last fetched: {analyticsFetchedAt
    ? new Date(analyticsFetchedAt).toLocaleString()
    : 'Unavailable'}
</p>
  <p>Source: Renfe GTFS-Realtime</p>

  {analyticsLoading ? (
    <p>Loading analytics...</p>
  ) : analyticsError ? (
    <p>{analyticsError}</p>
  ) : !renfeAnalytics ? (
    <p>Analytics data unavailable.</p>
  ) : (
    <>
      <h3>
        Total Alerts: {renfeAnalytics.total_alerts}
      </h3>

      <h3>Category Statistics</h3>

      
{Object.entries(
  renfeAnalytics.category_statistics
).map(([category, count]) => {
  const percentage = renfeAnalytics.total_alerts > 0
    ? (count / renfeAnalytics.total_alerts) * 100
    : 0

  return (
    <div key={category} className="analytics-item">
      <div className="analytics-label">
        <span>{category}</span>
        <strong>{count} ({percentage.toFixed(1)}%)</strong>
      </div>

      <div className="analytics-bar">
        <div
          className="analytics-bar-fill"
          style={{ width: `${percentage}%` }}
        />
      </div>
    </div>
  )
})}


      <h3>Impact Statistics</h3>

      {Object.entries(
        renfeAnalytics.impact_statistics
      ).map(([impact, count]) => (
        <p key={impact}>
          {impact}: {count}
        </p>
      ))}
    </>
  )}
</section>

<section className="panel" id="renfe-data-quality">
  <h2>Renfe Data Quality</h2>

  <p>Source: Renfe GTFS-Realtime</p>

  {qualityLoading ? (
    <p>Loading data quality report...</p>
  ) : qualityError ? (
    <p>{qualityError}</p>
  ) : !qualityReport ? (
    <p>Data quality report unavailable.</p>
  ) : (
    <>
      <h3>Data Completeness</h3>

      <p>
        Total Alerts: {qualityReport.completeness.total_alerts}
      </p>

      <p>
        Missing IDs: {qualityReport.completeness.missing_id}
      </p>

      <p>
        Missing Descriptions: {qualityReport.completeness.missing_description}
      </p>

      <p>
        Complete Alerts: {qualityReport.completeness.complete_alerts}
      </p>

      <h3>Data Freshness</h3>

      <p>
        Status: {qualityReport.freshness.status}
      </p>

      <p>
        Age: {qualityReport.freshness.age_seconds === null
          ? 'Unknown'
          : `${qualityReport.freshness.age_seconds} seconds`}
      </p>
    </>
  )}
</section>
<section className="panel" id="system-monitoring">
  <h2>System Monitoring</h2>

  {monitoringLoading && <p>Loading system metrics...</p>}

  {monitoringError && (
    <p className="error">{monitoringError}</p>
  )}

  {systemMetrics && (
    <div className="stats-grid">

      <div className="stat-card">
        <h3>API Requests</h3>
        <p>{systemMetrics.request_count}</p>
      </div>

      <div className="stat-card">
        <h3>API Errors</h3>
        <p>{systemMetrics.error_count}</p>
      </div>

      <div className="stat-card">
        <h3>Error Rate</h3>
        <p>{systemMetrics.error_rate_percent}%</p>
      </div>

      <div className="stat-card">
        <h3>Average Response Time</h3>
        <p>{systemMetrics.average_response_time_ms} ms</p>
      </div>

    </div>
  )}

  <p>Auto refresh: Every 30 seconds</p>
</section>
<section className="panel" id="renfe-alerts">
  <h2>Renfe Official Alerts</h2>

  <p>
    Source: Renfe GTFS-Realtime
  </p>
<p>
  Last fetched: {renfeAlertsFetchedAt
    ? new Date(renfeAlertsFetchedAt).toLocaleString()
    : 'Unavailable'}
</p>

<p>
  Feed timestamp: {renfeAlertsFeedTimestamp
    ? new Date(renfeAlertsFeedTimestamp).toLocaleString()
    : 'Unavailable'}
</p>
  {renfeLoading ? (
    <p>Loading Renfe alerts...</p>
  ) : renfeError ? (
    <p>{renfeError}</p>
  ) : renfeAlerts.length === 0 ? (
    <p>No Renfe alerts available.</p>
  ) : (
    <>
      <p>Total alerts: {renfeAlerts.length}</p>

      {renfeAlerts.map((alert) => (
        <div
          className="alert-item"
          key={alert.alert_id}
        >
          <strong>{alert.alert_id}</strong>
          <p>{alert.description}</p>
<p>Category: {alert.category}</p>
<p>Impact Level: {alert.impact}</p>
          <p>
            Routes: {alert.routes.length > 0
              ? alert.routes.join(', ')
              : 'Not specified'}
          </p>
        </div>
      ))}
    </>
  )}
</section>

<section className="panel" id="renfe-cancellations">
  <h2>Renfe Trip Cancellations</h2>

  <p>Source: Renfe GTFS-Realtime</p>
<p>
  Last fetched: {cancellationsFetchedAt
    ? new Date(cancellationsFetchedAt).toLocaleString()
    : 'Unavailable'}
</p>

<p>
  Feed timestamp: {cancellationsFeedTimestamp
    ? new Date(cancellationsFeedTimestamp).toLocaleString()
    : 'Unavailable'}
</p>
  {cancellationsLoading ? (
    <p>Loading cancelled trips...</p>
  ) : cancellationsError ? (
    <p>{cancellationsError}</p>
  ) : renfeCancellations.length === 0 ? (
    <p>No cancelled trips available.</p>
  ) : (
    <>
      <p>Total cancellations: {renfeCancellations.length}</p>

      {renfeCancellations.map((item, index) => (
        <div
          className="alert-item"
          key={`${item.update_id}-${index}`}
        >
          <strong>{item.status}</strong>
          <p>Trip ID: {item.trip_id}</p>
          <p>Update ID: {item.update_id}</p>
        </div>
      ))}
    </>
  )}
</section>

<section className="panel" id="anomaly-detection">
  <h2>Anomaly Detection</h2>

  {anomalies.length === 0 ? (
    <p>No anomalies detected.</p>
  ) : (
    anomalies.map((anomaly) => (
      <div
        className="alert-item"
        key={anomaly.train_id}
      >
        <strong>
          {anomaly.severity.toUpperCase()}
        </strong>

        <p>
          Train: {anomaly.train_id}
        </p>

        <p>
          Delay: {anomaly.delay_minutes} minutes
        </p>

        <p>
          Reason: {anomaly.reason}
        </p>
      </div>
    ))
  )}
</section>


<section className="panel" id="risk-analysis">
  <h2>Railway Risk Analysis</h2>

  {riskReports.length === 0 ? (
    <p>No risk reports available.</p>
  ) : (
    riskReports.map((report) => (
      <div
        className="alert-item"
        key={report.train_id}
      >
       <span className={`risk-badge ${report.risk_level}`}>
  {report.risk_level.toUpperCase()} RISK
</span>

        <p>
          Train: {report.train_id}
        </p>

        <p>
          Route: {report.departure_station} → {report.arrival_station}
        </p>

        <p>
          Delay: {report.delay_minutes} minutes
        </p>

        <p>
          Reason: {report.reason}
        </p>
      </div>
    ))
  )}
</section>
<section className="panel" id="knowledge-center">
  <h2>Railway Knowledge Center</h2>

  <p>
    Search railway regulations using AI semantic search.
  </p>

  <form onSubmit={handleKnowledgeSearch}>
    <input
      type="text"
      placeholder="Ask a railway regulation question..."
      value={knowledgeQuestion}
      onChange={(event) =>
        setKnowledgeQuestion(event.target.value)
      }
    />

    <button type="submit" disabled={knowledgeLoading}>
      {knowledgeLoading ? 'Searching...' : 'Search Regulations'}
    </button>
  </form>
  {knowledgeError && (
  <p className="error-message">
    {knowledgeError}
  </p>
)}

{knowledgeLoading && (
  <p>Searching railway regulations...</p>
)}

{knowledgeResults.length > 0 && (
  <div className="knowledge-results">
    <h3>Search Results</h3>

    <p>
      Question: {searchedQuestion}
    </p>

    {knowledgeResults.map((result, index) => (
      <div
        className="knowledge-result"
        key={`${result.source}-${result.page}-${index}`}
      >
        <h4>Result {index + 1}</h4>

        <p>
          <strong>Source:</strong> {result.source}
        </p>

        <p>
          <strong>Page:</strong> {result.page}
        </p>

        <p>
          <strong>Distance:</strong> {result.distance.toFixed(4)}
        </p>

        <p>{result.text}</p>
      </div>
    ))}
  </div>
)}
</section>
<section>
  <h2>Railway AI Assistant</h2>

  <textarea
    rows={3}
    placeholder="Ask a question about railway regulations..."
    value={assistantQuestion}
    onChange={(event) => setAssistantQuestion(event.target.value)}
  />

  <button
    type="button"
    onClick={handleAssistantAsk}
    disabled={assistantLoading}
  >
    {assistantLoading ? 'Searching...' : 'Ask AI'}
  </button>

  {assistantError && <p>{assistantError}</p>}

  {assistantAnswer && (
    <div>
      <h3>Answer</h3>
      <p style={{ whiteSpace: 'pre-wrap' }}>{assistantAnswer}</p>
    </div>
  )}

  {assistantSources.length > 0 && (
    <div>
      <h3>Sources</h3>
      <ul>
        {assistantSources.map((source, index) => (
          <li key={index}>
            {source.source} · Page {source.page}
          </li>
        ))}
      </ul>
    </div>
  )}
</section>
        <footer>
          RailMind AI · Demonstration data · Not live railway data
        </footer>

      </main>
    </div>
  )
}

export default App
