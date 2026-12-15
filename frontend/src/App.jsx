import { useCallback, useEffect, useState } from 'react'
import RailwayMap from './RailwayMap'
import './App.css'

function App() {
  const [statistics, setStatistics] = useState(null)
  const [trains, setTrains] = useState([])
  const [alerts, setAlerts] = useState([])
  const [anomalies, setAnomalies] = useState([])
  const [riskReports, setRiskReports] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [refreshing, setRefreshing] = useState(false)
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

async function handleRefresh() {
  setRefreshing(true)
  await loadDashboard()
  setRefreshing(false)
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

        <footer>
          RailMind AI · Demonstration data · Not live railway data
        </footer>

      </main>
    </div>
  )
}

export default App
