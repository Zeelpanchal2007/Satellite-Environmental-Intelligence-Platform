import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { Upload as UploadIcon, Image as ImageIcon, CheckCircle, AlertCircle } from 'lucide-react';
import { useNavigate } from 'react-router-dom';
import axios from 'axios';
import { toast } from 'react-toastify';

const UploadZone = ({ id, label, desc, required, file, setFile }) => {
  const [drag, setDrag] = useState(false);

  const handleDrop = (e) => {
    e.preventDefault();
    setDrag(false);
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      setFile(e.dataTransfer.files[0]);
    }
  };

  return (
    <motion.div 
      whileHover={{ y: -5 }}
      className={`relative glass-card flex flex-col items-center justify-center p-8 text-center border-2 border-dashed ${drag ? 'border-blue-500 bg-blue-500/10' : 'border-white/20'} overflow-hidden cursor-pointer`}
      onDragOver={(e) => { e.preventDefault(); setDrag(true); }}
      onDragLeave={() => setDrag(false)}
      onDrop={handleDrop}
      onClick={() => document.getElementById(id).click()}
    >
      <input 
        id={id} 
        type="file" 
        className="hidden" 
        accept="image/*" 
        onChange={(e) => { if(e.target.files[0]) setFile(e.target.files[0]) }} 
      />
      {file ? (
        <div className="absolute inset-0 bg-cover bg-center" style={{ backgroundImage: `url(${URL.createObjectURL(file)})`, opacity: 0.3 }} />
      ) : null}
      
      <div className="z-10 bg-slate-900/50 p-4 rounded-2xl backdrop-blur-md border border-white/10 flex flex-col items-center">
        {file ? <CheckCircle className="w-10 h-10 text-green-500 mb-3" /> : <ImageIcon className="w-10 h-10 text-slate-400 mb-3" />}
        <h4 className="text-white font-bold">{label}</h4>
        <p className="text-xs text-slate-400 mb-2">{desc}</p>
        <span className={`text-[10px] uppercase font-bold px-2 py-1 rounded-full ${required ? 'bg-blue-500/20 text-blue-400' : 'bg-white/10 text-slate-400'}`}>
          {required ? 'Required *' : 'Optional'}
        </span>
        {file && <span className="mt-2 text-xs truncate max-w-[150px] text-slate-300">{file.name}</span>}
      </div>
    </motion.div>
  );
};

const Upload = () => {
  const navigate = useNavigate();
  const [city, setCity] = useState(sessionStorage.getItem('selectedCity') || '');
  const [files, setFiles] = useState({ true_color: null, false_color: null, ndvi: null });
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!city) return toast.error('Please select a city');
    if (!files.true_color) return toast.error('True Color image is required');

    const formData = new FormData();
    formData.append('city', city);
    formData.append('true_color', files.true_color);
    if (files.false_color) formData.append('false_color', files.false_color);
    if (files.ndvi) formData.append('ndvi', files.ndvi);

    setLoading(true);
    try {
      const res = await axios.post('/api/upload-images', formData);
      if (res.data.success) {
        sessionStorage.setItem('preprocessingData', JSON.stringify(res.data));
        sessionStorage.setItem('selectedCity', city);
        toast.success('Images processed successfully!');
        
        // After upload, we'll navigate directly to Dashboard to show results
        setTimeout(() => navigate('/dashboard'), 1500);
      } else {
        toast.error(res.data.error || 'Upload failed');
      }
    } catch (err) {
      toast.error('Network error. Check console.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-5xl mx-auto px-6 py-12">
      <div className="text-center mb-16">
        <motion.h1 
          initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }}
          className="text-4xl font-bold font-['Space_Grotesk'] text-white mb-4"
        >
          📤 Upload Satellite Imagery
        </motion.h1>
        <p className="text-slate-400 max-w-2xl mx-auto">Upload 3 images per city: True Color, False Color (Red Band), and NDVI. The system will automatically preprocess, extract features, and run ML predictions.</p>
      </div>

      <motion.form 
        initial={{ opacity: 0, scale: 0.95 }} animate={{ opacity: 1, scale: 1 }}
        onSubmit={handleSubmit}
        className="glass-card mb-8"
      >
        <div className="mb-8">
          <label className="block text-sm font-bold text-slate-400 uppercase tracking-widest mb-2">Select Target City</label>
          <select 
            className="w-full bg-[#111827] border border-white/10 rounded-xl px-4 py-3 text-white focus:outline-none focus:border-blue-500 transition-colors"
            value={city}
            onChange={(e) => setCity(e.target.value)}
            required
          >
            <option value="">Choose a city...</option>
            {['Ahmedabad', 'Surat', 'Vadodara', 'Rajkot'].map(c => <option key={c} value={c}>{c}</option>)}
          </select>
        </div>

        <div className="grid md:grid-cols-3 gap-6 mb-8">
          <UploadZone 
            id="true_color" 
            label="True Color" 
            desc="RGB satellite image" 
            required={true} 
            file={files.true_color} 
            setFile={(f) => setFiles(p => ({ ...p, true_color: f }))} 
          />
          <UploadZone 
            id="false_color" 
            label="False Color" 
            desc="Near-infrared band" 
            file={files.false_color} 
            setFile={(f) => setFiles(p => ({ ...p, false_color: f }))} 
          />
          <UploadZone 
            id="ndvi" 
            label="NDVI Image" 
            desc="Vegetation index map" 
            file={files.ndvi} 
            setFile={(f) => setFiles(p => ({ ...p, ndvi: f }))} 
          />
        </div>

        <div className="bg-white/5 border border-white/5 rounded-xl p-4 mb-8 flex gap-4 items-start">
          <AlertCircle className="w-5 h-5 text-blue-400 flex-shrink-0 mt-0.5" />
          <ul className="text-sm text-slate-400 space-y-2">
            <li>✓ Supported formats: JPG, PNG, TIFF, BMP (Max 32MB)</li>
            <li>✓ Images are automatically registered and harmonized to WGS84</li>
            <li>✓ Missing optical bands will be approximated via ML imputation</li>
          </ul>
        </div>

        <div className="text-center">
          <button type="submit" disabled={loading} className={`btn-primary w-full md:w-auto md:min-w-[300px] ${loading ? 'opacity-70 cursor-wait' : ''}`}>
            {loading ? <span className="animate-pulse">🔬 Processing ML Pipeline...</span> : '🔬 Process & Analyze'}
          </button>
        </div>
      </motion.form>
    </div>
  );
};

export default Upload;
