import React from 'react';
import { motion } from 'framer-motion';

const FeatureCard = ({ number, title, desc, icon }) => (
  <motion.div whileHover={{ y: -5 }} className="glass-card flex gap-4">
    <div className="flex-shrink-0 w-12 h-12 rounded-full bg-blue-500/20 flex items-center justify-center text-blue-400 font-bold text-lg">
      {icon ? <span className="text-2xl">{icon}</span> : number}
    </div>
    <div>
      <h4 className="text-lg font-bold text-white mb-2">{title}</h4>
      <p className="text-slate-400 text-sm leading-relaxed">{desc}</p>
    </div>
  </motion.div>
);

const About = () => {
  return (
    <div className="max-w-5xl mx-auto px-6 py-12">
      <div className="text-center mb-16">
        <h1 className="text-4xl font-bold font-['Space_Grotesk'] text-white mb-4">Platform Architecture</h1>
        <p className="text-slate-400 max-w-2xl mx-auto text-lg">System architecture, data pipeline workflow, supported satellites, and technical details.</p>
      </div>

      <div className="grid md:grid-cols-2 gap-12 mb-20">
        <div>
          <h2 className="text-2xl font-bold text-white mb-6">🔄 End-to-End Workflow</h2>
          <div className="flex flex-col gap-4">
            <FeatureCard number="1" title="Image Upload" desc="Upload True Color, False Color (NIR), and NDVI satellite imagery for any supported Gujarat city." />
            <FeatureCard number="2" title="Preprocessing" desc="Compute NDVI, NDWI, vegetation/water flags, soil moisture, and heat index from raw bands." />
            <FeatureCard number="3" title="ML Predictions" desc="Run RandomForest (temperature, risk), KMeans (hotspot clustering), IsolationForest (anomaly detection)." />
            <FeatureCard number="4" title="AI Action Plan" desc="Rule-based intelligence engine generates comprehensive reports with identified problems, causes, and interventions." />
            <FeatureCard number="5" title="Web Dashboard" desc="Interactive visualization with maps, charts, pixel-level data, and actionable intelligence." />
          </div>
        </div>

        <div>
          <h2 className="text-2xl font-bold text-white mb-6">🛰️ Supported Missions</h2>
          <div className="grid grid-cols-1 gap-4">
            <FeatureCard icon="🌍" title="MODIS Terra" desc="NASA · 1km resolution · LST & NDVI features" />
            <FeatureCard icon="🛰️" title="Sentinel-2" desc="ESA · 10m resolution · True Color & NDWI" />
            <FeatureCard icon="📡" title="Landsat-8" desc="USGS · 30m resolution · Thermal & Optical" />
            <FeatureCard icon="🇮🇳" title="Resourcesat-2A" desc="ISRO · 5.8m resolution · Advanced Wide Field Sensor" />
            <FeatureCard icon="💧" title="SMAP" desc="NASA · 9km resolution · Soil Moisture Active Passive" />
          </div>
        </div>
      </div>

      <div className="glass-card mb-12 border-blue-500/20">
        <h2 className="text-2xl font-bold text-white mb-6 text-center">Tech Stack & Scalability</h2>
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 text-center">
          <div className="p-4 bg-white/5 rounded-xl border border-white/5"><div className="text-3xl mb-2">🐍</div><div className="font-bold text-white">Python/Flask</div></div>
          <div className="p-4 bg-white/5 rounded-xl border border-white/5"><div className="text-3xl mb-2">⚛️</div><div className="font-bold text-white">React/Vite</div></div>
          <div className="p-4 bg-white/5 rounded-xl border border-white/5"><div className="text-3xl mb-2">🧠</div><div className="font-bold text-white">Scikit-Learn</div></div>
          <div className="p-4 bg-white/5 rounded-xl border border-white/5"><div className="text-3xl mb-2">🗺️</div><div className="font-bold text-white">Leaflet & D3</div></div>
        </div>
      </div>
    </div>
  );
};

export default About;
