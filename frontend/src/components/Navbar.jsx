import React from 'react';
import { NavLink, Link } from 'react-router-dom';
import { Settings, BarChart3, Upload as UploadIcon, FileText, Info, LayoutDashboard } from 'lucide-react';
import { motion } from 'framer-motion';

const Navbar = () => {
  const navLinks = [
    { name: 'Home', path: '/', icon: <Settings className="w-4 h-4" /> },
    { name: 'Dashboard', path: '/dashboard', icon: <LayoutDashboard className="w-4 h-4" /> },
    { name: 'Upload', path: '/upload', icon: <UploadIcon className="w-4 h-4" /> },
    { name: 'Analytics', path: '/analytics', icon: <BarChart3 className="w-4 h-4" /> },
    { name: 'Action Plan', path: '/action-plan', icon: <FileText className="w-4 h-4" /> },
    { name: 'About', path: '/about', icon: <Info className="w-4 h-4" /> },
  ];

  return (
    <motion.nav 
      initial={{ y: -100 }}
      animate={{ y: 0 }}
      className="sticky top-0 z-50 flex items-center justify-between px-8 py-4 bg-[#0a0e1a]/80 backdrop-blur-xl border-b border-white/10"
    >
      <Link to="/" className="flex items-center gap-2 group">
        <span className="text-2xl font-bold font-['Space_Grotesk'] bg-gradient-to-r from-blue-400 to-indigo-400 bg-clip-text text-transparent group-hover:from-blue-300 group-hover:to-indigo-300 transition-all">
          ECOINTEL
        </span>
        <span className="text-2xl group-hover:rotate-12 transition-transform">🛰️</span>
      </Link>
      
      <div className="flex items-center gap-2">
        {navLinks.map((link) => (
          <NavLink
            key={link.path}
            to={link.path}
            className={({ isActive }) =>
              `flex items-center gap-2 px-4 py-2 text-sm font-medium rounded-lg transition-all duration-300 ${
                isActive 
                  ? 'text-primary bg-primary/10 shadow-[0_0_15px_rgba(59,130,246,0.15)] relative after:absolute after:-bottom-[17px] after:left-1/2 after:-translate-x-1/2 after:w-5 after:h-0.5 after:bg-primary after:rounded-full z-10' 
                  : 'text-slate-400 hover:text-white hover:bg-white/5'
              }`
            }
          >
            {link.icon}
            {link.name}
          </NavLink>
        ))}
      </div>
    </motion.nav>
  );
};

export default Navbar;
