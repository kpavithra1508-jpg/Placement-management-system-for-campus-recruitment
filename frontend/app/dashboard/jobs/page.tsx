"use client";

import { useEffect, useState } from "react";
import { Search, Briefcase, MapPin, Building2, Filter } from "lucide-react";

export default function JobsPage() {
  const [role, setRole] = useState("student");
  const [search, setSearch] = useState("");
  
  useEffect(() => {
    setRole(localStorage.getItem("role") || "student");
  }, []);

  const jobs = [
    { id: 1, title: "Frontend Developer", company: "TechFlow", location: "Remote", type: "Full-time", salary: "$120k", cgpa: 7.5 },
    { id: 2, title: "Data Scientist Intern", company: "DataSync", location: "New York", type: "Internship", salary: "$4k/mo", cgpa: 8.0 },
    { id: 3, title: "Backend Engineer", company: "CloudNet", location: "San Francisco", type: "Full-time", salary: "$140k", cgpa: 7.0 },
  ];

  return (
    <div>
      <header className="mb-8 flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl md:text-3xl font-extrabold tracking-tight">
            {role === "hr" ? "Manage Job Postings" : "Job Search & Filters"}
          </h1>
          <p className="text-sm text-slate-400">
            {role === "hr" ? "Create and manage your active recruitment pipelines." : "Discover and apply for opportunities matching your profile."}
          </p>
        </div>
        {role === "hr" && (
          <button className="bg-blue-600 hover:bg-blue-500 px-4 py-2 rounded-lg font-semibold text-sm transition">
            + Post New Job
          </button>
        )}
      </header>

      {role === "student" && (
        <div className="flex gap-4 mb-8">
          <div className="flex-1 flex items-center gap-3 bg-slate-900 border border-slate-800 rounded-xl px-4 py-3">
            <Search className="w-5 h-5 text-slate-500" />
            <input 
              type="text" 
              placeholder="Search by role or company..." 
              className="bg-transparent border-none outline-none text-sm w-full"
              value={search}
              onChange={e => setSearch(e.target.value)}
            />
          </div>
          <button className="bg-slate-800 border border-slate-700 px-4 py-3 rounded-xl flex items-center gap-2 hover:bg-slate-700 transition text-sm font-medium">
            <Filter className="w-4 h-4" /> Filters
          </button>
        </div>
      )}

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {jobs.filter(j => j.title.toLowerCase().includes(search.toLowerCase())).map(job => (
          <div key={job.id} className="glow-card p-6 rounded-2xl flex flex-col justify-between hover:scale-[1.02] transition-transform cursor-pointer">
            <div>
              <div className="flex justify-between items-start mb-4">
                <div className="w-12 h-12 bg-blue-500/10 rounded-xl flex items-center justify-center border border-blue-500/20">
                  <Building2 className="w-6 h-6 text-blue-400" />
                </div>
                <span className="bg-emerald-500/10 text-emerald-400 text-xs font-bold px-2.5 py-1 rounded-full border border-emerald-500/20">
                  {job.type}
                </span>
              </div>
              <h3 className="text-lg font-bold mb-1">{job.title}</h3>
              <p className="text-slate-400 text-sm mb-4 font-medium">{job.company}</p>
              
              <div className="flex flex-wrap gap-2 text-xs text-slate-300 mb-6">
                <span className="flex items-center gap-1 bg-slate-800 px-2 py-1 rounded"><MapPin className="w-3 h-3"/> {job.location}</span>
                <span className="flex items-center gap-1 bg-slate-800 px-2 py-1 rounded"><Briefcase className="w-3 h-3"/> Min CGPA: {job.cgpa}</span>
              </div>
            </div>
            
            <div className="flex items-center justify-between border-t border-slate-800 pt-4">
              <span className="font-bold text-blue-400">{job.salary}</span>
              <button className="bg-blue-600/20 hover:bg-blue-600 text-blue-400 hover:text-white px-4 py-1.5 rounded-lg text-xs font-bold transition">
                {role === "hr" ? "View Applicants" : "Apply Now"}
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
