"use client";

import Link from "next/link";
import { useState } from "react";
import { Briefcase, Shield, Award, Sparkles, TrendingUp, ChevronRight, MessageSquare, X } from "lucide-react";
import { motion, AnimatePresence } from "framer-motion";
import CountUp from "react-countup";

export default function LandingPage() {
  const [isChatOpen, setIsChatOpen] = useState(false);

  const containerVariants = {
    hidden: { opacity: 0 },
    visible: { 
      opacity: 1, 
      transition: { staggerChildren: 0.2, delayChildren: 0.1 } 
    }
  };

  const itemVariants = {
    hidden: { opacity: 0, y: 20 },
    visible: { 
      opacity: 1, y: 0,
      transition: { type: "spring", stiffness: 100 }
    }
  };

  const testimonials = [
    { quote: "Apex Placement AI completely transformed our hiring pipeline. It's fast and incredibly accurate.", name: "Sarah J.", role: "HR Manager, TechFlow" },
    { quote: "The resume ATS optimization feature helped me secure interviews at top companies almost instantly.", name: "Michael T.", role: "Computer Science Student" },
    { quote: "Predictive ML analytics gave us unprecedented insights into our cohort's placement trajectories.", name: "Dr. K. Patel", role: "Placement Officer" },
  ];

  return (
    <div className="min-h-screen bg-[#070b13] flex flex-col justify-between text-slate-100 selection:bg-blue-500/30">
      {/* Header */}
      <header className="border-b border-slate-800 bg-[#0a0f1d]/85 backdrop-blur-md sticky top-0 z-50 px-6 py-4 flex items-center justify-between">
        <div className="flex items-center gap-2">
          <Sparkles className="w-6 h-6 text-blue-500 animate-pulse" />
          <span className="font-bold text-xl tracking-tight bg-gradient-to-r from-blue-400 via-indigo-400 to-purple-400 bg-clip-text text-transparent">
            Apex Placement AI
          </span>
        </div>
        <nav className="hidden md:flex gap-6 text-sm text-slate-300">
          <a href="#features" className="hover:text-blue-400 transition-colors">Features</a>
          <a href="#statistics" className="hover:text-blue-400 transition-colors">Stats</a>
          <a href="#testimonials" className="hover:text-blue-400 transition-colors">Testimonials</a>
        </nav>
        <Link href="/auth" className="bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 text-white px-5 py-2 rounded-lg text-sm font-semibold transition shadow-md shadow-blue-500/10">
          Access Console
        </Link>
      </header>

      {/* Hero Section */}
      <main className="flex-1 flex flex-col items-center px-6 py-20 text-center relative overflow-hidden">
        {/* Glows */}
        <div className="absolute top-20 left-1/2 -translate-x-1/2 w-[500px] h-[500px] rounded-full bg-blue-500/10 blur-[120px] pointer-events-none" />
        <div className="absolute bottom-20 left-1/3 w-[300px] h-[300px] rounded-full bg-purple-500/10 blur-[100px] pointer-events-none" />

        <motion.div 
          className="max-w-4xl mx-auto z-10 pt-10"
          variants={containerVariants}
          initial="hidden"
          animate="visible"
        >
          <motion.div variants={itemVariants} className="inline-flex items-center gap-2 px-3 py-1 rounded-full border border-blue-500/30 bg-blue-500/5 text-blue-400 text-xs font-semibold uppercase tracking-wider mb-6">
            <Sparkles className="w-3.5 h-3.5" /> Next-Gen AI Placement System
          </motion.div>
          
          <motion.h1 variants={itemVariants} className="text-4xl md:text-6xl font-extrabold tracking-tight mb-6 bg-gradient-to-r from-white via-slate-100 to-slate-400 bg-clip-text text-transparent">
            Bridging Academics and Careers <br/>
            <span className="bg-gradient-to-r from-blue-400 to-indigo-400 bg-clip-text text-transparent">with Enterprise AI Intelligence</span>
          </motion.h1>
          
          <motion.p variants={itemVariants} className="text-lg text-slate-400 max-w-2xl mx-auto mb-10 leading-relaxed">
            A secure, role-based platform empowering Students to optimize resumes, HR Managers to post positions with automated assessments, and Placement Officers to manage dashboards with predictive ML analytics.
          </motion.p>

          <motion.div variants={itemVariants} className="flex flex-wrap gap-4 justify-center">
            <Link href="/auth" className="bg-blue-600 hover:bg-blue-500 px-8 py-3.5 rounded-xl font-bold transition flex items-center gap-2 shadow-lg shadow-blue-500/25">
              Launch Portal <ChevronRight className="w-5 h-5" />
            </Link>
            <a href="#features" className="bg-slate-800/80 hover:bg-slate-800 px-8 py-3.5 rounded-xl font-bold transition border border-slate-700">
              Explore Modules
            </a>
          </motion.div>
        </motion.div>

        {/* Animated Statistics Section */}
        <motion.section 
          id="statistics"
          initial={{ opacity: 0, y: 30 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, margin: "-100px" }}
          transition={{ duration: 0.8 }}
          className="w-full max-w-4xl mx-auto grid grid-cols-1 md:grid-cols-3 gap-8 mt-32 z-10 border-t border-b border-slate-800/60 py-12"
        >
          <div className="flex flex-col items-center justify-center">
            <span className="text-4xl font-extrabold text-white mb-2">
              <CountUp end={500} duration={2.5} />+
            </span>
            <span className="text-slate-400 text-sm uppercase tracking-wider font-semibold">Top Recruiters</span>
          </div>
          <div className="flex flex-col items-center justify-center">
            <span className="text-4xl font-extrabold text-blue-400 mb-2">
              <CountUp end={98} duration={2.5} />%
            </span>
            <span className="text-slate-400 text-sm uppercase tracking-wider font-semibold">Placement Rate</span>
          </div>
          <div className="flex flex-col items-center justify-center">
            <span className="text-4xl font-extrabold text-purple-400 mb-2">
              <CountUp end={10} duration={2.5} />k+
            </span>
            <span className="text-slate-400 text-sm uppercase tracking-wider font-semibold">Resumes Analyzed</span>
          </div>
        </motion.section>

        {/* Feature Cards Grid */}
        <section id="features" className="max-w-6xl mx-auto grid grid-cols-1 md:grid-cols-3 gap-8 mt-24 w-full text-left z-10">
          {[
            { icon: Briefcase, title: "Automated Job Pipeline", desc: "Companies post positions, configure CGPA thresholds, and review match compatibility in real-time.", color: "text-blue-400" },
            { icon: Sparkles, title: "AI Resume Optimization", desc: "Instant ATS ranking scoring, automated feedback generation, and targeted job recommendations.", color: "text-purple-400" },
            { icon: TrendingUp, title: "ML Placement Predictions", desc: "Advanced machine learning analytics predicting career placement probabilities based on cohort indicators.", color: "text-emerald-400" }
          ].map((feature, i) => (
            <motion.div 
              key={i}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ delay: i * 0.2 }}
              whileHover={{ y: -10, scale: 1.02 }}
              className="glow-card p-8 rounded-2xl cursor-pointer"
            >
              <feature.icon className={`w-8 h-8 ${feature.color} mb-4`} />
              <h3 className="text-lg font-bold mb-2">{feature.title}</h3>
              <p className="text-sm text-slate-400">{feature.desc}</p>
            </motion.div>
          ))}
        </section>

        {/* Interactive Testimonials Carousel */}
        <section id="testimonials" className="max-w-4xl mx-auto mt-32 z-10 w-full mb-10">
          <h2 className="text-2xl font-bold text-center mb-10">Trusted By The Best</h2>
          <div className="flex flex-col gap-6">
             <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                {testimonials.map((t, i) => (
                  <motion.div 
                    key={i}
                    initial={{ opacity: 0, scale: 0.9 }}
                    whileInView={{ opacity: 1, scale: 1 }}
                    viewport={{ once: true }}
                    transition={{ delay: i * 0.2 }}
                    className="bg-slate-800/40 p-6 rounded-2xl border border-slate-700/50 flex flex-col justify-between"
                  >
                    <p className="text-sm text-slate-300 italic mb-4">"{t.quote}"</p>
                    <div>
                      <h4 className="font-semibold text-white">{t.name}</h4>
                      <p className="text-xs text-slate-400">{t.role}</p>
                    </div>
                  </motion.div>
                ))}
             </div>
          </div>
        </section>
      </main>

      {/* Floating AI Assistant Chat Widget */}
      <div className="fixed bottom-6 right-6 z-50">
        <AnimatePresence>
          {isChatOpen && (
            <motion.div 
              initial={{ opacity: 0, y: 20, scale: 0.9 }}
              animate={{ opacity: 1, y: 0, scale: 1 }}
              exit={{ opacity: 0, y: 20, scale: 0.9 }}
              className="bg-slate-900 border border-slate-700 rounded-2xl shadow-2xl w-80 h-96 mb-4 flex flex-col overflow-hidden"
            >
              <div className="bg-blue-600 p-4 flex justify-between items-center">
                <span className="font-semibold text-white flex items-center gap-2">
                  <Sparkles className="w-4 h-4" /> AI Assistant
                </span>
                <button onClick={() => setIsChatOpen(false)} className="text-white/80 hover:text-white transition">
                  <X className="w-5 h-5" />
                </button>
              </div>
              <div className="flex-1 p-4 flex flex-col gap-3 overflow-y-auto bg-slate-900/50">
                <div className="bg-slate-800 p-3 rounded-lg rounded-tl-none text-sm self-start max-w-[85%] text-slate-200">
                  Hi there! How can I assist you with Apex Placement AI today?
                </div>
              </div>
              <div className="p-3 border-t border-slate-800">
                <input 
                  type="text" 
                  placeholder="Ask a question..." 
                  className="w-full bg-slate-800 rounded-lg px-4 py-2 text-sm text-white outline-none focus:ring-1 focus:ring-blue-500"
                />
              </div>
            </motion.div>
          )}
        </AnimatePresence>
        
        <motion.button 
          whileHover={{ scale: 1.1 }}
          whileTap={{ scale: 0.9 }}
          onClick={() => setIsChatOpen(!isChatOpen)}
          className="w-14 h-14 bg-gradient-to-r from-blue-600 to-purple-600 rounded-full flex items-center justify-center shadow-lg shadow-blue-500/25 hover:shadow-blue-500/40 transition-shadow ml-auto"
        >
          {isChatOpen ? <X className="w-6 h-6 text-white" /> : <MessageSquare className="w-6 h-6 text-white" />}
        </motion.button>
      </div>

      {/* Footer */}
      <footer className="border-t border-slate-800 bg-[#060a12] py-8 text-center text-xs text-slate-500 relative z-10">
        &copy; {new Date().getFullYear()} Apex Placement AI Portal. Built for Enterprise Placement Management.
      </footer>
    </div>
  );
}
