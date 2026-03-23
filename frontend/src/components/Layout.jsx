import React from 'react';
import Navbar from './Navbar';
import { ToastContainer } from 'react-toastify';
import 'react-toastify/dist/ReactToastify.css';
import { motion, AnimatePresence } from 'framer-motion';
import { useLocation } from 'react-router-dom';

const Layout = ({ children }) => {
  const location = useLocation();

  return (
    <div className="relative min-h-screen text-slate-200">
      {/* Background Blobs Animation */}
      <div className="bg-blobs">
        <div className="blob-1 blob"></div>
        <div className="blob-2 blob"></div>
        <div className="blob-3 blob"></div>
      </div>
      
      <Navbar />

      <AnimatePresence mode="wait">
        <motion.main
          key={location.pathname}
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          exit={{ opacity: 0, y: -20 }}
          transition={{ duration: 0.3 }}
          className="relative z-10"
        >
          {children}
        </motion.main>
      </AnimatePresence>
      
      <footer className="text-center mt-20 pb-10 text-slate-500 text-sm">
        <p>Built with 🛰️ Premium Satellite Intelligence Stack</p>
        <p className="mt-2">React · Vite · Tailwind CSS · Flask · scikit-learn</p>
      </footer>
      
      <ToastContainer 
        position="bottom-right" 
        theme="dark" 
        toastClassName="bg-surface/90 backdrop-blur-md border border-white/10 text-white rounded-xl"
      />
    </div>
  );
};

export default Layout;
