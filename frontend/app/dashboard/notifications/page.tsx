"use client";

import { Bell, Briefcase, Sparkles, AlertCircle } from "lucide-react";

export default function NotificationsPage() {
  const notifications = [
    { id: 1, title: "New Job Match!", message: "TechFlow is hiring Frontend Developers. Your profile is an 85% match.", time: "2 hours ago", icon: Sparkles, color: "text-purple-400 bg-purple-500/10" },
    { id: 2, title: "Application Update", message: "Your application for Backend Engineer at CloudNet is now Under Review.", time: "1 day ago", icon: Briefcase, color: "text-blue-400 bg-blue-500/10" },
    { id: 3, title: "Action Required", message: "Please update your resume with recent project links to boost ATS score.", time: "3 days ago", icon: AlertCircle, color: "text-amber-400 bg-amber-500/10" },
  ];

  return (
    <div className="max-w-3xl">
      <header className="mb-8">
        <h1 className="text-2xl md:text-3xl font-extrabold tracking-tight">Notifications Center</h1>
        <p className="text-sm text-slate-400">Stay updated on your placement activities and alerts.</p>
      </header>

      <div className="space-y-4">
        {notifications.map(note => {
          const Icon = note.icon;
          return (
            <div key={note.id} className="glow-card p-4 md:p-6 rounded-2xl flex gap-4 items-start">
              <div className={`p-3 rounded-xl ${note.color}`}>
                <Icon className="w-5 h-5" />
              </div>
              <div className="flex-1">
                <div className="flex justify-between items-start mb-1">
                  <h4 className="font-bold text-slate-200">{note.title}</h4>
                  <span className="text-xs text-slate-500">{note.time}</span>
                </div>
                <p className="text-sm text-slate-400">{note.message}</p>
              </div>
            </div>
          )
        })}
      </div>
    </div>
  );
}
