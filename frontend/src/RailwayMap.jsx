
import {
  MapContainer,
  TileLayer,
  Marker,
  Popup
} from 'react-leaflet'

import { useState } from 'react'
import L from 'leaflet'
import 'leaflet/dist/leaflet.css'

// Green marker for on-time trains
const greenIcon = new L.Icon({
  iconUrl: 'https://raw.githubusercontent.com/pointhi/leaflet-color-markers/master/img/marker-icon-2x-green.png',
  shadowUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-shadow.png',
  iconSize: [25, 41],
  iconAnchor: [12, 41],
  popupAnchor: [1, -34],
  shadowSize: [41, 41]
})

// Red marker for delayed trains
const redIcon = new L.Icon({
  iconUrl: 'https://raw.githubusercontent.com/pointhi/leaflet-color-markers/master/img/marker-icon-2x-red.png',
  shadowUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-shadow.png',
  iconSize: [25, 41],
  iconAnchor: [12, 41],
  popupAnchor: [1, -34],
  shadowSize: [41, 41]
})

function RailwayMap({ trains }) {
  const [filter, setFilter] = useState('all')

  // Calculate train statistics
  const totalTrains = trains.length

  const onTimeTrains = trains.filter(
    (train) => train.status === 'on_time'
  ).length

  const delayedTrains = trains.filter(
    (train) => train.status === 'delayed'
  ).length

  // Filter trains displayed on the map
  const filteredTrains = trains.filter((train) => {
    if (filter === 'all') return true
    return train.status === filter
  })

  return (
    <div className="map-container">

      <div className="map-heading">
        <h2>Railway Network Map</h2>
        <span>DEMO · Simulated locations</span>
      </div>

      {/* Train statistics */}
      <div className="map-statistics">
        <div className="map-stat-card">
          <h3>Total Trains</h3>
          <p>{totalTrains}</p>
        </div>

        <div className="map-stat-card">
          <h3>On Time</h3>
          <p>{onTimeTrains}</p>
        </div>

        <div className="map-stat-card">
          <h3>Delayed</h3>
          <p>{delayedTrains}</p>
        </div>
      </div>

      {/* Filter buttons */}
      <div className="map-filters">
        <button
          className={filter === 'all' ? 'active' : ''}
          onClick={() => setFilter('all')}
        >
          All Trains
        </button>

        <button
          className={filter === 'on_time' ? 'active' : ''}
          onClick={() => setFilter('on_time')}
        >
          On Time
        </button>

        <button
          className={filter === 'delayed' ? 'active' : ''}
          onClick={() => setFilter('delayed')}
        >
          Delayed
        </button>
      </div>

      {/* Railway map */}
      <MapContainer
        center={[40.5, -3.2]}
        zoom={6}
        style={{ height: '450px', width: '100%' }}
      >
        <TileLayer
          attribution='&copy; OpenStreetMap contributors'
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        />

        {filteredTrains.map((train) => (
          <Marker
            key={train.train_id}
            position={[train.latitude, train.longitude]}
            icon={
              train.status === 'delayed'
                ? redIcon
                : greenIcon
            }
          >
            <Popup>
              <strong>{train.train_id}</strong>
              <br />
              {train.departure_station} → {train.arrival_station}
              <br />
              Status: {train.status}
              <br />
              Delay: {train.delay_minutes} minutes
              <br />
              <strong>
                Simulated location — not live GPS
              </strong>
            </Popup>
          </Marker>
        ))}
      </MapContainer>

      <div className="map-legend">
        <span>🟢 On Time</span>
        <span>🔴 Delayed</span>
      </div>

    </div>
  )
}

export default RailwayMap
