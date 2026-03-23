import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import axios from 'axios';
import { toast } from 'react-toastify';
import { DownloadCloud, Printer, BrainCircuit, AlertTriangle, Lightbulb } from 'lucide-react';

const ActionPlan = () => {
  const [city, setCity] = useState(sessionStorage.getItem('selectedCity') || '');
  const [planData, setPlanData] = useState(null);
  const [loading, setLoading] = useState(false);

  const fetchSummary = async (targetCity) => {
    if (!targetCity) return toast.error('Please select a city first');
    setLoading(true);
    setCity(targetCity);
    
    try {
      const res = await axios.post('/api/llm-summary', { city: targetCity });
      if (res.data.success) {
        setPlanData(res.data);
      } else {
        toast.error(res.data.error || 'Failed to generate plan');
      }
    } catch (e) {
      toast.error('Network error during AI generation');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (city) {
      fetchSummary(city);
    }
  }, []);

  const handleDownload = () => {
    const csvRows = [['City', 'Section', 'Content']];
    if (planData?.action_plan) {
      const p = planData.action_plan;
      p.problems.forEach((prob, i) => csvRows.push([city, 'Problem', prob.replace(/,/g, ';')]));
      p.causes.forEach((cause, i) => csvRows.push([city, 'Cause', cause.replace(/,/g, ';')]));
      p.solutions.forEach((sol, i) => csvRows.push([city, 'Solution', sol.replace(/,/g, ';')]));
    }
    const blob = new Blob([csvRows.map(r => r.join(',')).join('\n')], { type: 'text/csv' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `${city}_AI_Action_Plan.csv`;
    a.click();
    toast.success('Report downloaded');
  };

  return (
    <div className="max-w-4xl mx-auto px-6 py-12">
      <div className="text-center mb-12">
        <motion.div initial={{ scale: 0 }} animate={{ scale: 1 }} className="inline-block p-4 rounded-full bg-indigo-500/20 text-indigo-400 mb-6">
          <BrainCircuit className="w-12 h-12" />
        </motion.div>
        <motion.h1 initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} className="text-4xl font-bold font-['Space_Grotesk'] text-white mb-4">
          Autonomic Action Planner
        </motion.h1>
        <p className="text-slate-400">Rule-based analytical engine generating comprehensive strategy and impact mitigation tasks.</p>
      </div>

      <div className="glass-card mb-8 flex flex-col md:flex-row gap-4 justify-between items-center bg-[#111827]/80">
        <div className="w-full md:w-auto flex flex-1 gap-4 items-center">
           <select 
             className="w-full md:max-w-[300px] bg-white/5 border border-white/10 rounded-xl px-4 py-3 focus:outline-none focus:border-indigo-500"
             value={city}
             onChange={(e) => fetchSummary(e.target.value)}
           >
             <option value="">Select Target Region...</option>
             {['Ahmedabad', 'Surat', 'Vadodara', 'Rajkot'].map(c => <option key={c} value={c}>{c}</option>)}
           </select>
        </div>
        <div className="flex gap-4 w-full md:w-auto">
          {planData && (
             <>
               <button onClick={handleDownload} className="btn-secondary flex items-center justify-center gap-2"><DownloadCloud className="w-4 h-4" /> CSV</button>
               <button onClick={() => window.print()} className="btn-secondary flex items-center justify-center gap-2 pt-[10px] pb-[10px]"><Printer className="w-4 h-4" /> Print</button>
             </>
          )}
        </div>
      </div>

      {loading && (
        <div className="glass-card flex flex-col items-center justify-center py-20 text-indigo-400">
           <div className="w-16 h-16 border-4 border-indigo-500/30 border-t-indigo-500 rounded-full animate-[spin_0.8s_linear_infinite] mb-6 shadow-[0_0_30px_rgba(99,102,241,0.5)]" />
           <p className="font-['Space_Grotesk'] text-lg animate-pulse tracking-widest uppercase font-bold text-white">Synthesizing Directives...</p>
        </div>
      )}

      {!loading && !planData && city && (
        <div className="glass-card text-center py-20 text-slate-500">
           <AlertTriangle className="w-12 h-12 mx-auto mb-4 opacity-50" />
           Querying database telemetry for {city}...
        </div>
      )}

      {!loading && planData && planData.action_plan && (
        <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} className="space-y-8 print:text-black">
          {/* Executive Summary */}
          <div className={`glass-card border-l-4 ${planData.action_plan.risk_level === 'HIGH' ? 'border-l-red-500' : 'border-l-amber-500'}`}>
             <h2 className="text-2xl font-bold font-['Space_Grotesk'] text-white mb-4">🎯 Executive Summary</h2>
             <p className="text-lg text-slate-300 leading-relaxed font-serif tracking-wide">{planData.action_plan.summary}</p>
          </div>

          {/* Identified Constraints */}
          <div>
            <h3 className="text-xl font-bold font-['Space_Grotesk'] flex items-center gap-2 mb-4 text-red-400">
               <AlertTriangle className="w-5 h-5" /> Threat Analysis
            </h3>
            <div className="grid gap-4">
              {planData.action_plan.problems?.map((prob, i) => (
                <div key={i} className="glass-card bg-red-950/20 border-red-500/20 p-5">
                   <h4 className="font-bold text-red-400 mb-2 truncate text-balance">{prob}</h4>
                   <div className="text-sm text-slate-400 mt-3 pl-4 border-l-2 border-red-500/30">
                     <span className="font-bold text-white">Root Cause:</span> {planData.action_plan.causes[i]}
                   </div>
                   <div className="text-sm text-slate-400 mt-2 pl-4 border-l-2 border-red-500/30">
                     <span className="font-bold text-white">Impact Vector:</span> {planData.action_plan.impacts[i]}
                   </div>
                </div>
              ))}
            </div>
          </div>

          {/* Recommended Directives */}
          <div>
            <h3 className="text-xl font-bold font-['Space_Grotesk'] flex items-center gap-2 mb-4 text-emerald-400 mt-12">
               <Lightbulb className="w-5 h-5" /> Mitigation Imperatives
            </h3>
            <div className="space-y-3">
               {planData.action_plan.solutions?.map((sol, i) => (
                 <div key={i} className="glass-card bg-emerald-950/20 border-emerald-500/20 p-4 pl-6 relative">
                    <span className="absolute left-0 top-0 bottom-0 w-1 bg-emerald-500 rounded-l-full"></span>
                    <p className="text-slate-300 leading-relaxed">{sol}</p>
                 </div>
               ))}
            </div>
          </div>
        </motion.div>
      )}
    </div>
  );
};

export default ActionPlan;
