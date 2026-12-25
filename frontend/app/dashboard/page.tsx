"use client";

import { useEffect, useState } from "react";
import {
  User, Award, CheckCircle, AlertTriangle, Sparkles, Cpu, UploadCloud
} from "lucide-react";

export default function DashboardOverview() {
  const [role, setRole] = useState("student");
  const [userProfile, setUserProfile] = useState<any>(null);

  // States
  const [cgpa, setCgpa] = useState(8.5);
  const [backlogs, setBacklogs] = useState(0);
  const [skills, setSkills] = useState("react, node, postgres, docker");
  const [prediction, setPrediction] = useState<any>(null);
  const [atsScore, setAtsScore] = useState<any>(null);
  const [uploading, setUploading] = useState(false);

  const stats = {
    totalStudents: 1420,
    placedStudents: 980,
    pendingOffers: 45,
    topPackage: "$145,000"
  };

  useEffect(() => {
    const storedRole = localStorage.getItem("role") || "student";
    setRole(storedRole);
    setUserProfile({
      first_name: storedRole.charAt(0).toUpperCase() + storedRole.slice(1),
      last_name: "User"
    });
  }, []);

  const handlePredict = async () => {
    const skillsCount = skills.split(",").length;
    const prob = Math.min(Math.max(0.3 + (cgpa / 10) * 0.5 - backlogs * 0.15 + skillsCount * 0.05, 0.05), 0.99);
    setPrediction({
      probability: Math.round(prob * 100),
      status: prob >= 0.6 ? "Highly Likely" : "Action Needed"
    });
  };

  const handleResumeUpload = () => {
    setUploading(true);
    setTimeout(() => {
      setUploading(false);
      setAtsScore({
        score: 82,
        ats: 88,
        feedback: "Great technical formatting. Add more cloud deployment metrics."
      });
    }, 1500);
  };

  return (
    <div>
      <header className="mb-8">
        <h1 className="text-2xl md:text-3xl font-extrabold tracking-tight">
          {role.toUpperCase()} Console Dashboard
        </h1>
        <p className="text-sm text-slate-400">
          Welcome back, {userProfile?.first_name}. Monitor your status, configurations, and tasks.
        </p>
      </header>

      {/* STATS OVERVIEW CARDS */}
      <section className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
        {[
          { label: "Cohort Registered", val: stats.totalStudents, icon: User, color: "text-blue-400 bg-blue-500/5 border-blue-500/20" },
          { label: "Aggregate Placed", val: stats.placedStudents, icon: CheckCircle, color: "text-emerald-400 bg-emerald-500/5 border-emerald-500/20" },
          { label: "Unplaced Candidates", val: stats.totalStudents - stats.placedStudents, icon: AlertTriangle, color: "text-amber-400 bg-amber-500/5 border-amber-500/20" },
          { label: "Top Base CTC Offered", val: stats.topPackage, icon: Award, color: "text-purple-400 bg-purple-500/5 border-purple-500/20" }
        ].map((s, idx) => {
          const Icon = s.icon;
          return (
            <div key={idx} className={`p-4 md:p-6 rounded-2xl border ${s.color} bg-slate-900/40`}>
              <div className="flex justify-between items-center mb-2">
                <span className="text-xs text-slate-400 font-medium">{s.label}</span>
                <Icon className="w-4 h-4" />
              </div>
              <div className="text-2xl font-bold">{s.val}</div>
            </div>
          );
        })}
      </section>

      {role === "student" && (
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          {/* AI Resume Scorer */}
          <div className="glow-card p-6 md:p-8 rounded-2xl">
            <h3 className="text-lg font-bold mb-4 flex items-center gap-2">
              <Cpu className="text-blue-400 w-5 h-5" /> AI Resume Analyzer & ATS
            </h3>
            <p className="text-sm text-slate-400 mb-6">
              Upload your resume PDF to calculate matching scores and receive key formatting suggestions.
            </p>

            <div className="border-2 border-dashed border-slate-800 rounded-xl p-8 text-center bg-slate-950/20 cursor-pointer hover:border-blue-500/50 transition relative">
              <input
                type="file"
                onChange={handleResumeUpload}
                className="absolute inset-0 opacity-0 cursor-pointer"
              />
              <UploadCloud className="w-10 h-10 text-slate-500 mx-auto mb-3" />
              <div className="text-sm font-semibold">{uploading ? "Analyzing resume..." : "Click or drag resume file"}</div>
              <div className="text-xs text-slate-500 mt-1">PDF or DOCX (max 5MB)</div>
            </div>

            {atsScore && (
              <div className="mt-6 bg-slate-900/50 border border-slate-800 p-4 rounded-xl">
                <div className="flex items-center justify-between mb-2">
                  <span className="text-xs uppercase font-semibold text-slate-400">ATS Rating</span>
                  <span className="text-sm font-bold text-blue-400">{atsScore.ats}% Match</span>
                </div>
                <p className="text-xs text-slate-300">{atsScore.feedback}</p>
              </div>
            )}
          </div>

          {/* ML Predictor */}
          <div className="glow-card p-6 md:p-8 rounded-2xl">
            <h3 className="text-lg font-bold mb-4 flex items-center gap-2">
              <Sparkles className="text-purple-400 w-5 h-5" /> ML Placement Predictor
            </h3>
            <p className="text-sm text-slate-400 mb-6">
              Enter your performance metrics to calculate placement probability.
            </p>

            <div className="space-y-4">
              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-xs text-slate-400 mb-1">CGPA</label>
                  <input
                    type="number"
                    step="0.1"
                    value={cgpa}
                    onChange={(e) => setCgpa(parseFloat(e.target.value))}
                    className="w-full bg-slate-950/50 border border-slate-800 rounded-xl px-4 py-2.5 text-sm"
                  />
                </div>
                <div>
                  <label className="block text-xs text-slate-400 mb-1">Backlogs</label>
                  <input
                    type="number"
                    value={backlogs}
                    onChange={(e) => setBacklogs(parseInt(e.target.value))}
                    className="w-full bg-slate-950/50 border border-slate-800 rounded-xl px-4 py-2.5 text-sm"
                  />
                </div>
              </div>

              <div>
                <label className="block text-xs text-slate-400 mb-1">Skills (comma separated)</label>
                <input
                  type="text"
                  value={skills}
                  onChange={(e) => setSkills(e.target.value)}
                  className="w-full bg-slate-950/50 border border-slate-800 rounded-xl px-4 py-2.5 text-sm"
                />
              </div>

              <button
                onClick={handlePredict}
                className="w-full bg-gradient-to-r from-purple-600 to-indigo-600 hover:from-purple-500 hover:to-indigo-500 text-white font-bold py-2.5 rounded-xl transition"
              >
                Predict Success Rate
              </button>

              {prediction && (
                <div className="mt-4 bg-purple-500/5 border border-purple-500/10 p-4 rounded-xl flex items-center justify-between">
                  <div>
                    <div className="text-xs text-slate-400 uppercase">Probability</div>
                    <div className="text-xl font-bold text-purple-400">{prediction.probability}%</div>
                  </div>
                  <div>
                    <div className="text-xs text-slate-400 uppercase">Recommendation</div>
                    <div className="text-sm font-semibold">{prediction.status}</div>
                  </div>
                </div>
              )}
            </div>
          </div>
        </div>
      )}
      
      {role === "hr" && (
        <div className="glow-card p-6 md:p-8 rounded-2xl">
          <h3 className="text-lg font-bold mb-4">Quick Statistics</h3>
          <p className="text-sm text-slate-400 mb-6">
            Review your active postings and applications in the "Job Postings" tab.
          </p>
        </div>
      )}
    </div>
  );
}
