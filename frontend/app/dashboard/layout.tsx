"use client";

import { useEffect, useState } from "react";
import { useRouter, usePathname } from "next/navigation";
import Link from "next/link";
import {
  Sparkles, User, Briefcase, Bell, LayoutDashboard, FileText
} from "lucide-react";
import { motion, AnimatePresence } from "framer-motion";

export default function DashboardLayout({ children }: { children: React.ReactNode }) {
  const router = useRouter();
  const pathname = usePathname();
  const [role, setRole] = useState("student");
  const [userProfile, setUserProfile] = useState<any>(null);
  const [mounted, setMounted] = useState(false);

  useEffect(() => {
    setMounted(true);
    const storedRole = localStorage.getItem("role") || "student";
    setRole(storedRole);
    setUserProfile({
      first_name: storedRole.charAt(0).toUpperCase() + storedRole.slice(1),
      last_name: "User",
      email: `${storedRole}@university.edu`
    });
  }, []);

  const handleLogout = () => {
    localStorage.clear();
    router.push("/");
  };

  const navItems = [
    { name: "Overview", path: "/dashboard", icon: LayoutDashboard },
    { name: "Profile", path: "/dashboard/profile", icon: User },
    { name: role === "hr" ? "Job Postings" : "Job Search", path: "/dashboard/jobs", icon: Briefcase },
    { name: "Applications", path: "/dashboard/applications", icon: FileText, hideFor: ["hr", "officer", "admin"] },
    { name: "Notifications", path: "/dashboard/notifications", icon: Bell },
  ];

  if (!mounted) return null;

  return (
    <div className="min-h-screen bg-[#070b13] flex text-slate-200 selection:bg-blue-500/30">
      {/* Sidebar */}
      <aside className="w-64 border-r border-slate-800 bg-[#0a0f1d] p-6 flex-col justify-between hidden md:flex sticky top-0 h-screen">
        <div>
          <Link href="/" className="flex items-center gap-2 mb-8 hover:opacity-80 transition">
            <Sparkles className="w-5 h-5 text-blue-500 animate-pulse" />
            <span className="font-bold text-lg bg-gradient-to-r from-blue-400 to-indigo-400 bg-clip-text text-transparent">
              Apex Portal
            </span>
          </Link>

          <nav className="space-y-2">
            <div className="text-xs font-semibold uppercase text-slate-500 tracking-wider mb-3">Navigation</div>
            {navItems.filter(item => !item.hideFor?.includes(role)).map((item) => {
              const Icon = item.icon;
              const isActive = pathname === item.path;
              return (
                <Link
                  key={item.path}
                  href={item.path}
                  className={`w-full text-left px-4 py-2.5 rounded-xl font-medium text-sm flex items-center gap-3 transition-all relative ${
                    isActive
                      ? "bg-blue-500/10 text-blue-400 border border-blue-500/20 shadow-[0_0_15px_rgba(59,130,246,0.1)]"
                      : "text-slate-400 hover:text-slate-200 hover:bg-slate-800/50 border border-transparent"
                  }`}
                >
                  <Icon className={`w-4 h-4 ${isActive ? "text-blue-400" : ""}`} /> 
                  {item.name}
                  {isActive && (
                    <motion.div layoutId="sidebar-active" className="absolute left-0 w-1 h-8 bg-blue-500 rounded-r-md" />
                  )}
                </Link>
              );
            })}
          </nav>
        </div>

        <div>
          <div className="border-t border-slate-800 pt-4 mb-4">
            <div className="text-xs text-slate-400">Signed in as:</div>
            <div className="font-semibold text-sm truncate">{userProfile?.email}</div>
          </div>
          <button
            onClick={handleLogout}
            className="w-full bg-slate-800/80 hover:bg-slate-800 border border-slate-700 text-xs font-semibold py-2.5 rounded-xl transition hover:border-red-500/50 hover:text-red-400"
          >
            Sign Out
          </button>
        </div>
      </aside>

      {/* Main Content Area */}
      <main className="flex-1 overflow-y-auto">
        <div className="max-w-7xl mx-auto min-h-screen flex flex-col">
          {/* Mobile Header */}
          <header className="md:hidden flex items-center justify-between p-4 border-b border-slate-800 bg-[#0a0f1d]">
            <div className="flex items-center gap-2">
              <Sparkles className="w-5 h-5 text-blue-500" />
              <span className="font-bold">Apex Portal</span>
            </div>
            <button onClick={handleLogout} className="text-xs font-semibold px-3 py-1.5 bg-slate-800 border border-slate-700 rounded-lg">
              Sign Out
            </button>
          </header>
          
          <div className="flex-1 p-6 md:p-10 relative overflow-hidden">
             <AnimatePresence mode="wait">
               <motion.div
                 key={pathname}
                 initial={{ opacity: 0, y: 10 }}
                 animate={{ opacity: 1, y: 0 }}
                 exit={{ opacity: 0, y: -10 }}
                 transition={{ duration: 0.2 }}
               >
                 {children}
               </motion.div>
             </AnimatePresence>
          </div>
        </div>
      </main>
    </div>
  );
}
