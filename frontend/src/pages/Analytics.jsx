import React, { useEffect, useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import axios from 'axios';
import { useNavigate } from 'react-router-dom';
import { MapContainer, TileLayer, CircleMarker, Tooltip } from 'react-leaflet';
import 'leaflet/dist/leaflet.css';
import { Line, Bar } from 'react-chartjs-2';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  PointElement,
  LineElement,
  Title,
  Tooltip as ChartTooltip,
  Legend,
} from 'chart.js';

ChartJS.register(CategoryScale, LinearScale, BarElement, PointElement, LineElement, Title, ChartTooltip, Legend);

const CityCard = ({ cityData, onClick }) => {
  const getBadgeColor = (level) => {
    switch (level) {
      case 'HIGH': return 'bg-red-500/20 text-red-500 border-red-500/50';
      case 'MEDIUM': return 'bg-amber-500/20 text-amber-500 border-amber-500/50';
      default: return 'bg-green-500/20 text-green-500 border-green-500/50';
    }
  };

  return (
    <motion.div 
      whileHover={{ y: -5 }} 
      onClick={() => onClick(cityData.city)}
      className="glass-card cursor-pointer group hover:bg-white/5 transition-all"
    >
      <div className="flex items-center gap-4 mb-6">
        <div className="w-12 h-12 rounded-xl bg-gradient-to-br from-blue-500 to-indigo-500 flex items-center justify-center text-xl shadow-[0_0_15px_rgba(59,130,246,0.3)] group-hover:shadow-[0_0_25px_rgba(59,130,246,0.5)] transition-all">
          🏙️
        </div>
        <div>
          <h3 className="text-xl font-bold font-['Space_Grotesk'] text-white">{cityData.city}</h3>
          <span className={`text-[10px] font-bold px-2 py-0.5 rounded-full border ${getBadgeColor(cityData.risk_level)}`}>
            {cityData.risk_level} RISK
          </span>
        </div>
      </div>

      <div className="space-y-3 pt-4 border-t border-white/10">
        <div className="flex justify-between text-sm"><span className="text-slate-400">Temperature</span><span className="font-mono text-white">{cityData.temperature}°C</span></div>
        <div className="flex justify-between text-sm"><span className="text-slate-400">Pollution Index</span><span className="font-mono text-white">{cityData.pollution_index.toFixed(1)}</span></div>
        <div className="flex justify-between text-sm"><span className="text-slate-400">Vegetation</span><span className="font-mono text-white">{cityData.vegetation_index}</span></div>
        <div className="flex justify-between text-sm"><span className="text-slate-400">Soil Moisture</span><span className="font-mono text-white">{cityData.soil_moisture}</span></div>
        {cityData.is_anomaly && (
          <div className="mt-4 text-xs font-bold text-red-400 bg-red-400/10 px-3 py-2 rounded-lg text-center flex items-center justify-center gap-2">
            ⚠️ Anomaly Detected
          </div>
        )}
      </div>
    </motion.div>
  );
};

const Analytics = () => {
  const [cities, setCities] = useState([]);
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();

  useEffect(() => {
    const fetchComparison = async () => {
      try {
        const res = await axios.get('/api/city-comparison');
        if (res.data.success) {
          setCities(res.data.cities);
        }
      } catch (e) {
        console.error(e);
      } finally {
        setLoading(false);
      }
    };
    fetchComparison();
  }, []);

  const handleCityClick = (city) => {
    sessionStorage.setItem('selectedCity', city);
    navigate('/dashboard');
  };

  return (
    <div className="max-w-7xl mx-auto px-6 py-12">
      <div className="text-center mb-16">
        <motion.h1 
          initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }}
          className="text-4xl font-bold font-['Space_Grotesk'] text-white mb-4"
        >
          📊 Environmental Analytics
        </motion.h1>
        <p className="text-slate-400 max-w-2xl mx-auto">ML-powered predictions using RandomForest, KMeans, and IsolationForest models. Compare cities and explore interactive visualizations.</p>
      </div>

      {loading ? (
        <div className="flex flex-col items-center justify-center h-64 opacity-50">
          <div className="w-12 h-12 border-4 border-blue-500/20 border-t-blue-500 rounded-full animate-spin mb-4" />
          <p className="font-['Space_Grotesk'] animate-pulse">Aggregating Satellite Telemetry...</p>
        </div>
      ) : (
        <motion.div 
          initial={{ opacity: 0 }} animate={{ opacity: 1 }}
          className="grid md:grid-cols-2 lg:grid-cols-4 gap-6"
        >
          {cities.map((city, i) => (
            <motion.div key={city.city} initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: i * 0.1 }}>
              <CityCard cityData={city} onClick={handleCityClick} />
            </motion.div>
          ))}
        </motion.div>
      )}

      {/* Global Heatmap Overview */}
      {!loading && cities.length > 0 && (
        <motion.div 
          initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.5 }}
          className="glass-card mt-12 overflow-hidden flex flex-col items-center relative"
        >
          <div className="w-full flex justify-between items-center mb-6">
            <h3 className="text-2xl font-bold font-['Space_Grotesk'] text-white">🗺️ Regional Overview</h3>
            <span className="text-sm font-medium px-3 py-1 bg-blue-500/20 text-blue-400 rounded-full">Gujarat State Level</span>
          </div>
          <div className="w-full h-[500px] rounded-xl overflow-hidden shadow-[0_0_30px_rgba(0,0,0,0.5)] border border-white/10 relative z-0">
            <MapContainer center={[22.2587, 71.1924]} zoom={7} style={{ height: '100%', width: '100%', backgroundColor: '#0a0e1a' }} scrollWheelZoom={false}>
              <TileLayer
                url="https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png"
                attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors &copy; <a href="https://carto.com/attributions">CARTO</a>'
              />
              {cities.map((city) => (
                <CircleMarker
                  key={city.city}
                  center={[city.latitude, city.longitude]}
                  radius={15 + (city.pollution_index / 10)}
                  pathOptions={{ 
                    color: city.risk_level === 'HIGH' ? '#ef4444' : city.risk_level === 'MEDIUM' ? '#f59e0b' : '#10b981', 
                    fillColor: city.risk_level === 'HIGH' ? '#ef4444' : city.risk_level === 'MEDIUM' ? '#f59e0b' : '#10b981', 
                    fillOpacity: 0.5 
                  }}
                >
                  <Tooltip direction="top" offset={[0, -10]} opacity={1}>
                    <div className="text-slate-900 font-bold font-['Space_Grotesk']">
                      {city.city}<br />
                      AQI: {city.pollution_index.toFixed(1)}<br />
                      Temp: {city.temperature}°C
                    </div>
                  </Tooltip>
                </CircleMarker>
              ))}
            </MapContainer>
          </div>
        </motion.div>
      )}
    </div>
  );
};

export default Analytics;
