"use client";

import { useEffect, useState } from "react";
import { User, Mail, Phone, MapPin, Building, GraduationCap } from "lucide-react";

export default function ProfilePage() {
  const [role, setRole] = useState("student");
  
  useEffect(() => {
    setRole(localStorage.getItem("role") || "student");
  }, []);

  return (
    <div>
      <header className="mb-8">
        <h1 className="text-2xl md:text-3xl font-extrabold tracking-tight">Profile Information</h1>
        <p className="text-sm text-slate-400">Manage your personal details and account settings.</p>
      </header>
      
      <div className="glow-card p-6 md:p-10 rounded-2xl max-w-3xl">
        <div className="flex items-center gap-6 mb-8">
          <div className="w-24 h-24 bg-gradient-to-tr from-blue-600 to-purple-600 rounded-full flex items-center justify-center text-3xl font-bold">
            {role === "student" ? "S" : "H"}
          </div>
          <div>
            <h2 className="text-2xl font-bold">{role === "student" ? "Sarah Jenkins" : "TechFlow Inc."}</h2>
            <p className="text-blue-400 flex items-center gap-1 mt-1 text-sm">
              <Mail className="w-4 h-4" /> {role === "student" ? "sarah.j@university.edu" : "careers@techflow.com"}
            </p>
          </div>
        </div>
        
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {role === "student" ? (
            <>
              <div>
                <label className="block text-xs text-slate-400 mb-1">Degree Program</label>
                <div className="flex items-center gap-2 bg-slate-900/50 p-3 rounded-xl border border-slate-800">
                  <GraduationCap className="w-4 h-4 text-slate-400" />
                  <span className="text-sm font-medium">B.Tech Computer Science</span>
                </div>
              </div>
              <div>
                <label className="block text-xs text-slate-400 mb-1">Phone</label>
                <div className="flex items-center gap-2 bg-slate-900/50 p-3 rounded-xl border border-slate-800">
                  <Phone className="w-4 h-4 text-slate-400" />
                  <span className="text-sm font-medium">+1 (555) 123-4567</span>
                </div>
              </div>
            </>
          ) : (
            <>
              <div>
                <label className="block text-xs text-slate-400 mb-1">Industry</label>
                <div className="flex items-center gap-2 bg-slate-900/50 p-3 rounded-xl border border-slate-800">
                  <Building className="w-4 h-4 text-slate-400" />
                  <span className="text-sm font-medium">Enterprise Software</span>
                </div>
              </div>
              <div>
                <label className="block text-xs text-slate-400 mb-1">Headquarters</label>
                <div className="flex items-center gap-2 bg-slate-900/50 p-3 rounded-xl border border-slate-800">
                  <MapPin className="w-4 h-4 text-slate-400" />
                  <span className="text-sm font-medium">San Francisco, CA</span>
                </div>
              </div>
            </>
          )}
        </div>
        
        <div className="mt-8 flex justify-end">
          <button className="bg-blue-600 hover:bg-blue-500 px-6 py-2 rounded-lg font-semibold text-sm transition">
            Save Changes
          </button>
        </div>
      </div>
    </div>
  );
}
