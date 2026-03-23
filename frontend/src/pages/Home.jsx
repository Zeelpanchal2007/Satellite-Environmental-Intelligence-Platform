import React, { useEffect, useState } from 'react';
import { motion } from 'framer-motion';
import { MapPin, Activity, ShieldAlert, Satellite, Zap } from 'lucide-react';
import { useNavigate } from 'react-router-dom';
import axios from 'axios';

const Counter = ({ value, label, icon: Icon }) => {
  return (
    <motion.div 
      whileHover={{ y: -5, scale: 1.02 }}
      className="glass-card flex flex-col items-center justify-center p-6 text-center"
    >
      <div className="w-12 h-12 rounded-full bg-gradient-to-br from-blue-500/20 to-purple-500/20 flex items-center justify-center mb-4 text-blue-400">
        <Icon className="w-6 h-6" />
      </div>
      <motion.div 
        initial={{ opacity: 0, scale: 0.5 }}
        animate={{ opacity: 1, scale: 1 }}
        transition={{ duration: 0.5 }}
        className="text-4xl font-bold font-['Space_Grotesk'] text-white mb-2"
      >
        {value}
      </motion.div>
      <div className="text-sm text-slate-400 font-medium uppercase tracking-wider">{label}</div>
    </motion.div>
  );
};

const Home = () => {
  const navigate = useNavigate();
  const [stats, setStats] = useState({ hotspots: 12, cities: 4, models: 4, feeds: 6 });
  const [cityInput, setCityInput] = useState('');
  
  const handleAnalyze = () => {
    if(!cityInput) return;
    sessionStorage.setItem('selectedCity', cityInput);
    navigate('/upload');
  };

  return (
    <div className="max-w-7xl mx-auto px-6 py-12">
      {/* Hero Section */}
      <div className="text-center mt-10 mb-20 relative">
        <motion.div 
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-blue-500/10 border border-blue-500/20 text-blue-400 text-sm font-medium mb-8"
        >
          <span className="w-2 h-2 rounded-full bg-green-500 animate-pulse" />
          Platform Active · Processing Satellite Data
        </motion.div>
        
        <motion.h1 
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.1 }}
          className="text-5xl md:text-7xl font-bold font-['Space_Grotesk'] tracking-tight mb-6 bg-clip-text text-transparent bg-gradient-to-br from-white via-slate-200 to-slate-500"
        >
          Unified Environmental<br />Intelligence Platform
        </motion.h1>
        
        <motion.p 
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.2 }}
          className="text-lg text-slate-400 max-w-2xl mx-auto mb-10 leading-relaxed"
        >
          Advanced satellite image preprocessing, ML-powered environmental analytics, 
          and AI-generated action plans for sustainable urban planning across Gujarat.
        </motion.p>
        
        <motion.div 
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.3 }}
          className="flex flex-col sm:flex-row items-center justify-center gap-4"
        >
          <button onClick={() => navigate('/upload')} className="btn-primary w-full sm:w-auto">
            <Satellite className="w-5 h-5 inline mr-2" /> Upload Imagery
          </button>
          <button onClick={() => navigate('/analytics')} className="btn-secondary w-full sm:w-auto">
            <Activity className="w-5 h-5 inline mr-2" /> View Analytics
          </button>
        </motion.div>
      </div>

      {/* Stats Board */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-6 mb-20">
        <Counter value={stats.cities} label="Cities Supported" icon={MapPin} />
        <Counter value={stats.models} label="ML Models Active" icon={Zap} />
        <Counter value={stats.hotspots} label="Hotspots Detected" icon={ShieldAlert} />
        <Counter value={stats.feeds} label="Satellite Feeds" icon={Satellite} />
      </div>

      {/* Quick Analysis */}
      <motion.div 
        initial={{ opacity: 0, scale: 0.95 }}
        whileInView={{ opacity: 1, scale: 1 }}
        viewport={{ once: true }}
        className="glass-card max-w-2xl mx-auto text-center"
      >
        <h3 className="text-2xl font-bold text-white mb-6">⚡ Quick Analysis</h3>
        <div className="flex flex-col md:flex-row gap-4 justify-center">
          <input 
            type="text" 
            placeholder="Enter city name (e.g. Ahmedabad)"
            className="flex-1 bg-[#1a2235] border border-white/10 rounded-xl px-4 py-3 text-white focus:outline-none focus:border-blue-500 transition-colors"
            value={cityInput}
            onChange={(e) => setCityInput(e.target.value)}
          />
          <button onClick={handleAnalyze} className="btn-primary whitespace-nowrap">
            Analyze City
          </button>
        </div>
        <div className="mt-4 flex flex-wrap justify-center gap-2">
          {['Ahmedabad', 'Surat', 'Vadodara', 'Rajkot'].map(city => (
            <button key={city} onClick={() => { setCityInput(city); handleAnalyze(); }} className="px-3 py-1 rounded-full bg-white/5 border border-white/5 text-sm hover:bg-white/10 transition-colors">
              📍 {city}
            </button>
          ))}
        </div>
      </motion.div>
    </div>
  );
};

export default Home;
