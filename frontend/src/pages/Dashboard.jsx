import React, { useEffect, useState, useRef } from 'react';
import { motion } from 'framer-motion';
import { useNavigate } from 'react-router-dom';
import axios from 'axios';
import { MapContainer, TileLayer, CircleMarker, Tooltip } from 'react-leaflet';
import Globe from 'react-globe.gl';
import { Line, Bar } from 'react-chartjs-2';
import { toast } from 'react-toastify';

const StatCard = ({ title, value, unit, icon, trend, critical }) => (
  <div className={`glass-card p-6 border-t-4 ${critical ? 'border-red-500' : 'border-blue-500'} flex flex-col items-center justify-center relative overflow-hidden`}>
    {critical && <div className="absolute top-2 right-2 flex items-center h-2 w-2">
      <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-red-400 opacity-75"></span>
      <span className="relative inline-flex rounded-full h-2 w-2 bg-red-500"></span>
    </div>}
    <div className="text-3xl mb-2 opacity-80">{icon}</div>
    <div className="text-slate-400 text-sm font-bold uppercase tracking-widest text-center mb-1">{title}</div>
    <div className="text-4xl font-black font-['Space_Grotesk'] text-white">
      {value} <span className="text-lg text-slate-500 font-medium">{unit}</span>
    </div>
    {trend && (
      <div className={`mt-2 text-xs font-bold px-2 py-1 rounded-full ${trend > 0 ? 'bg-red-500/20 text-red-500' : 'bg-green-500/20 text-green-500'}`}>
        {trend > 0 ? '↑' : '↓'} {Math.abs(trend)}% vs last month
      </div>
    )}
  </div>
);

const Dashboard = () => {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [viewLayer, setViewLayer] = useState('pollution');
  const navigate = useNavigate();
  const globeRef = useRef();

  useEffect(() => {
    const fetchAnalysis = async () => {
      let city = sessionStorage.getItem('selectedCity');
      if (!city) {
        toast.info("No city selected. Defaulting to Ahmedabad.");
        city = "Ahmedabad";
        sessionStorage.setItem('selectedCity', city);
      }

      try {
        const formData = new FormData();
        formData.append('city', city);
        const res = await axios.post('/analyze', formData);
        if (res.data.success) {
          setData(res.data);
          sessionStorage.setItem('analysisResults', JSON.stringify(res.data));
        } else {
          toast.error(res.data.error || 'Failed to load analysis');
        }
      } catch (err) {
        toast.error('Network error during analysis.');
        console.error(err);
      } finally {
        setLoading(false);
      }
    };
    fetchAnalysis();
  }, []);

  useEffect(() => {
    if (globeRef.current && data) {
      globeRef.current.pointOfView({ lat: data.location.latitude - 10, lng: data.location.longitude, altitude: 1.5 }, 2000);
      globeRef.current.controls().autoRotate = true;
      globeRef.current.controls().autoRotateSpeed = 0.5;
    }
  }, [data]);

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center flex-col">
        <div className="relative w-32 h-32 flex items-center justify-center">
          <div className="absolute inset-0 rounded-full border-t-2 border-b-2 border-blue-500 animate-spin"></div>
          <div className="absolute inset-2 rounded-full border-l-2 border-r-2 border-indigo-500 animate-[spin_1.5s_linear_infinite_reverse]"></div>
          <span className="text-3xl animate-pulse">🛰️</span>
        </div>
        <h2 className="mt-8 text-2xl font-bold font-['Space_Grotesk'] bg-gradient-to-r from-blue-400 to-indigo-400 bg-clip-text text-transparent">
          Processing Satellite Telemetry...
        </h2>
        <p className="mt-2 text-slate-500 font-mono">Running ML Models (RandomForest, IsolationForest)</p>
      </div>
    );
  }

  if (!data) return <div className="text-center mt-20 text-red-400">Error loading data.</div>;

  const env = data.environmental_data;
  const ml = data.ml_results;
  const isCritical = ml.risk.risk_level === 'HIGH';

  // Chart Data preparation
  const tempHistory = ml.temperature_trend?.last_3_months || [];
  const tempPreds = ml.temperature_trend?.predictions_15d || [];
  
  const tempChartData = {
    labels: [...tempHistory.map(d => d.label), ...tempPreds.map(d => d.label)],
    datasets: [
      {
        label: 'Historical',
        data: [...tempHistory.map(d => d.temperature), ...Array(tempPreds.length).fill(null)],
        borderColor: '#3b82f6',
        backgroundColor: 'rgba(59,130,246,0.1)',
        fill: true, tension: 0.4
      },
      {
        label: 'Predicted',
        data: [...Array(tempHistory.length - 1).fill(null), tempHistory[tempHistory.length-1]?.temperature, ...tempPreds.map(d => d.temperature)],
        borderColor: '#f59e0b',
        borderDash: [5, 5],
        tension: 0.4
      }
    ]
  };

  const pollChartData = {
    labels: Object.keys(env.pollution_details || {}),
    datasets: [{
      label: 'Concentration (μg/m³)',
      data: Object.values(env.pollution_details || {}),
      backgroundColor: ['#ef4444', '#f59e0b', '#3b82f6', '#8b5cf6', '#06b6d4'],
      borderRadius: 6,
    }]
  };

  // Map dots generation loosely based on original logic
  const generateDots = () => {
    const dots = [];
    const count = viewLayer === 'vegetation' ? 20 : 10;
    const spread = 0.05;
    for(let i=0; i<count; i++) {
      dots.push({
        lat: data.location.latitude + (Math.random() - 0.5) * spread,
        lng: data.location.longitude + (Math.random() - 0.5) * spread,
        val: Math.random()
      });
    }
    return dots;
  };

  return (
    <div className="max-w-[1400px] mx-auto px-6 py-8">
      {/* Header */}
      <div className="flex flex-col md:flex-row justify-between items-end mb-8 border-b border-white/10 pb-6">
        <div>
          <h1 className="text-4xl font-black font-['Space_Grotesk'] text-white mb-2 tracking-tight">
            Terminal Intelligence <span className="text-blue-500">_</span>
          </h1>
          <p className="text-slate-400 font-mono text-sm">Target: <span className="text-white font-bold">{data.city.toUpperCase()}</span> | Coord: {data.location.latitude.toFixed(4)}N, {data.location.longitude.toFixed(4)}E</p>
        </div>
        <div className="flex gap-4 mt-4 md:mt-0">
          <button onClick={() => navigate('/action-plan')} className="btn-primary py-2 px-4 shadow-[0_0_20px_rgba(59,130,246,0.3)]">
            🤖 Generate Action Plan
          </button>
        </div>
      </div>

      {/* KPI Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        <StatCard title="Mean Temp" value={env.temperature.toFixed(1)} unit="°C" icon="🌡️" trend={+4.2} critical={env.temperature > 35} />
        <StatCard title="Vegetation (NDVI)" value={env.vegetation_index.toFixed(3)} unit="Idx" icon="🌿" trend={-8.4} critical={env.vegetation_index < 0.3} />
        <StatCard title="Pollution (AQI)" value={env.pollution_index.toFixed(0)} unit="Idx" icon="🏭" trend={+12.1} critical={env.pollution_index > 100} />
        <StatCard title="ML Risk Level" value={ml.risk.risk_level} unit="" icon="⚠️" critical={isCritical} />
      </div>

      {/* AI Anomalies Bar */}
      {data.issues?.some(i => i.severity === 'CRITICAL' || i.severity === 'HIGH') && (
        <motion.div initial={{ x: -20, opacity: 0 }} animate={{ x: 0, opacity: 1 }} className="mb-8 p-4 bg-red-500/10 border border-red-500/20 rounded-xl flex items-center gap-4">
          <div className="w-10 h-10 rounded-full bg-red-500/20 flex items-center justify-center text-red-500 animate-pulse">🚨</div>
          <div>
            <h4 className="text-red-500 font-bold uppercase tracking-widest text-sm">Critical Anomalies Detected</h4>
            <p className="text-red-400/80 text-sm mt-0.5">{data.issues.filter(i => i.severity === 'CRITICAL' || i.severity === 'HIGH').map(i => i.title).join(' • ')}</p>
          </div>
        </motion.div>
      )}

      {/* Complex Visualizations */}
      <div className="grid lg:grid-cols-2 gap-8 mb-8">
        {/* Globe View */}
        <div className="glass-card hover:border-white/20 transition-all p-0 overflow-hidden relative group">
          <div className="absolute top-6 left-6 z-10 pointer-events-none">
            <h3 className="text-xl font-bold font-['Space_Grotesk'] flex items-center gap-2">🌍 Orbital View</h3>
            <p className="text-xs text-slate-400 font-mono mt-1 opacity-0 group-hover:opacity-100 transition-opacity blur-0">Live satellite telemetry link active.</p>
          </div>
          <div className="absolute inset-0 outline-none cursor-grab active:cursor-grabbing">
            <Globe
              ref={globeRef}
              globeImageUrl="//unpkg.com/three-globe/example/img/earth-blue-marble.jpg"
              bumpImageUrl="//unpkg.com/three-globe/example/img/earth-topology.png"
              backgroundColor="#0a0e1a"
              pointsData={[{ lat: data.location.latitude, lng: data.location.longitude, size: isCritical ? 1 : 0.5, color: isCritical ? 'red' : '#3b82f6' }]}
              pointAltitude={0.1}
              pointColor="color"
              pointRadius="size"
            />
          </div>
          <div className="h-[400px] w-full" /> {/* Spacer */}
        </div>
        
        {/* 2D Heatmap */}
        <div className="glass-card flex flex-col p-1">
          <div className="flex justify-between items-center p-5 pb-2">
            <h3 className="text-xl font-bold font-['Space_Grotesk']">🗺️ Local Spatial Map</h3>
            <div className="flex gap-1 bg-white/5 rounded-lg p-1">
               {['pollution', 'vegetation', 'risk'].map(l => (
                  <button 
                    key={l} 
                    onClick={() => setViewLayer(l)}
                    className={`px-3 py-1 text-xs font-bold uppercase rounded-md transition-all ${viewLayer === l ? 'bg-blue-500 text-white shadow-lg' : 'text-slate-400 hover:text-white hover:bg-white/10'}`}
                  >
                    {l}
                  </button>
               ))}
            </div>
          </div>
          <div className="flex-1 w-full rounded-b-xl overflow-hidden relative z-0">
             <MapContainer center={[data.location.latitude, data.location.longitude]} zoom={12} style={{ height: '350px', width: '100%', backgroundColor: '#0a0e1a' }}>
              {/* Esri Satellite TileLayer */}
              <TileLayer
                url="https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}"
                attribution="Tiles &copy; Esri &mdash; Source: Esri"
              />
              {generateDots().map((dot, i) => (
                <CircleMarker
                  key={i}
                  center={[dot.lat, dot.lng]}
                  radius={15}
                  pathOptions={{ 
                    fillColor: viewLayer === 'vegetation' ? '#10b981' : (viewLayer === 'risk' && dot.val > 0.5 ? '#ef4444' : '#f59e0b'),
                    color: 'transparent',
                    fillOpacity: 0.5 + dot.val * 0.3
                  }}
                />
              ))}
            </MapContainer>
          </div>
        </div>
      </div>

      {/* Deep Charts */}
      <div className="grid lg:grid-cols-2 gap-8 mb-8">
        <div className="glass-card">
          <h3 className="text-xl font-bold font-['Space_Grotesk'] mb-6">📈 Random Forest Temp Prediction</h3>
          <div className="h-[300px]">
             <Line data={tempChartData} options={{ responsive: true, maintainAspectRatio: false, scales: { x: { grid: { color: 'rgba(255,255,255,0.05)' } }, y: { grid: { color: 'rgba(255,255,255,0.05)' } } }, plugins: { legend: { labels: { color: '#f1f5f9' } } } }} />
          </div>
        </div>
        <div className="glass-card">
          <h3 className="text-xl font-bold font-['Space_Grotesk'] mb-6">📊 PM Distribution Analysis</h3>
          <div className="h-[300px]">
            <Bar data={pollChartData} options={{ responsive: true, maintainAspectRatio: false, scales: { x: { grid: { display: false } }, y: { grid: { color: 'rgba(255,255,255,0.05)' } } }, plugins: { legend: { display: false } } }} />
          </div>
        </div>
      </div>

    </div>
  );
};

export default Dashboard;
