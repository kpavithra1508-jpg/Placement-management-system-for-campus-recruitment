"use client";

import { Clock, CheckCircle2, XCircle, ChevronRight } from "lucide-react";

export default function ApplicationsPage() {
  const applications = [
    { id: 1, role: "Frontend Developer", company: "TechFlow", status: "Interview", date: "Oct 24, 2026", color: "text-blue-400" },
    { id: 2, role: "Backend Engineer", company: "CloudNet", status: "Under Review", date: "Oct 20, 2026", color: "text-amber-400" },
    { id: 3, role: "Data Scientist", company: "DataSync", status: "Offer Extended", date: "Oct 15, 2026", color: "text-emerald-400" },
    { id: 4, role: "UI Designer", company: "CreativeCo", status: "Rejected", date: "Oct 05, 2026", color: "text-red-400" }
  ];

  return (
    <div>
      <header className="mb-8">
        <h1 className="text-2xl md:text-3xl font-extrabold tracking-tight">Application Tracker</h1>
        <p className="text-sm text-slate-400">Track the real-time status of your job applications.</p>
      </header>

      <div className="glow-card rounded-2xl overflow-hidden">
        <div className="overflow-x-auto">
          <table className="w-full text-left text-sm">
            <thead className="bg-slate-900/50">
              <tr className="text-slate-400 border-b border-slate-800">
                <th className="py-4 px-6 font-medium">Position</th>
                <th className="py-4 px-6 font-medium">Company</th>
                <th className="py-4 px-6 font-medium">Applied Date</th>
                <th className="py-4 px-6 font-medium">Current Status</th>
                <th className="py-4 px-6 font-medium text-right">Action</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800/50">
              {applications.map(app => (
                <tr key={app.id} className="hover:bg-slate-800/20 transition group cursor-pointer">
                  <td className="py-4 px-6 font-semibold text-white">{app.role}</td>
                  <td className="py-4 px-6 text-slate-300">{app.company}</td>
                  <td className="py-4 px-6 text-slate-400">{app.date}</td>
                  <td className="py-4 px-6">
                    <span className={`flex items-center gap-1.5 font-medium ${app.color}`}>
                      {app.status === "Offer Extended" ? <CheckCircle2 className="w-4 h-4"/> : app.status === "Rejected" ? <XCircle className="w-4 h-4" /> : <Clock className="w-4 h-4"/>}
                      {app.status}
                    </span>
                  </td>
                  <td className="py-4 px-6 text-right">
                    <button className="text-slate-500 hover:text-blue-400 transition flex items-center justify-end gap-1 w-full font-medium">
                      Details <ChevronRight className="w-4 h-4" />
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
