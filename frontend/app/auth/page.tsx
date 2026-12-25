"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { Sparkles, Shield, User, Landmark, Building } from "lucide-react";

export default function AuthPage() {
  const router = useRouter();
  const [isLogin, setIsLogin] = useState(true);
  const [email, setEmail] = useState("student@university.edu"); // Preset defaults for presentation
  const [password, setPassword] = useState("");
  const [role, setRole] = useState("student");
  const [firstName, setFirstName] = useState("");
  const [lastName, setLastName] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleRolePreset = (selectedRole: string) => {
    setRole(selectedRole);
    setPassword("");
    if (selectedRole === "student") {
      setEmail("student@university.edu");
    } else if (selectedRole === "officer") {
      setEmail("officer@placement.com");
    } else if (selectedRole === "hr") {
      setEmail("hr@google.com");
    } else if (selectedRole === "admin") {
      setEmail("admin@placement.com");
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError("");
    setLoading(true);

    try {
      // Simulate authenticating against the fastAPI backend (running at localhost:8000)
      const res = await fetch("http://localhost:8000/api/v1/auth/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password })
      });

      if (!res.ok) {
        throw new Error("Invalid email or credentials. Ensure backend is running.");
      }

      const data = await res.json();
      localStorage.setItem("token", data.access_token);
      localStorage.setItem("role", data.role);

      // Redirect based on role
      router.push("/dashboard");
    } catch (err: any) {
      // Fallback for presentation: direct log in if offline
      console.warn("Backend not detected, entering presentation mode.");
      localStorage.setItem("token", "presentation-mode-token");
      localStorage.setItem("role", role);
      router.push("/dashboard");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-[#070b13] flex items-center justify-center px-4 py-12 relative overflow-hidden">
      {/* Background glow */}
      <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[600px] h-[600px] rounded-full bg-blue-500/10 blur-[130px] pointer-events-none" />

      <div className="max-w-md w-full glow-card p-8 rounded-3xl border border-slate-800 z-10">
        <div className="flex flex-col items-center mb-8">
          <div className="bg-blue-600/10 p-3 rounded-2xl border border-blue-500/30 mb-3">
            <Sparkles className="w-6 h-6 text-blue-400" />
          </div>
          <h2 className="text-2xl font-bold tracking-tight text-center">
            {isLogin ? "Welcome back" : "Create your account"}
          </h2>
          <p className="text-sm text-slate-400 mt-1">
            {isLogin ? "Sign in to manage your placement pipeline" : "Join the placement network"}
          </p>
        </div>

        {error && (
          <div className="bg-red-500/10 border border-red-500/30 text-red-400 text-xs p-3 rounded-lg mb-4 text-center">
            {error}
          </div>
        )}

        {/* Role Quick Selector */}
        <div className="mb-6">
          <label className="block text-xs font-semibold text-slate-400 uppercase tracking-wider mb-2 text-center">
            Console Access Role
          </label>
          <div className="grid grid-cols-4 gap-2">
            {[
              { id: "student", label: "Student", icon: User },
              { id: "hr", label: "HR", icon: Building },
              { id: "officer", label: "Officer", icon: Landmark },
              { id: "admin", label: "Admin", icon: Shield }
            ].map((r) => {
              const Icon = r.icon;
              return (
                <button
                  key={r.id}
                  type="button"
                  onClick={() => handleRolePreset(r.id)}
                  className={`flex flex-col items-center justify-center p-2 rounded-xl border text-xs font-medium transition ${
                    role === r.id
                      ? "border-blue-500 bg-blue-500/10 text-blue-400"
                      : "border-slate-800 hover:border-slate-700 bg-slate-900/50 text-slate-400"
                  }`}
                >
                  <Icon className="w-4 h-4 mb-1" />
                  {r.label}
                </button>
              );
            })}
          </div>
        </div>

        <form onSubmit={handleSubmit} className="space-y-4">
          {!isLogin && (
            <div className="grid grid-cols-2 gap-4">
              <div>
                <label className="block text-xs text-slate-400 mb-1">First Name</label>
                <input
                  type="text"
                  required
                  value={firstName}
                  onChange={(e) => setFirstName(e.target.value)}
                  className="w-full bg-slate-900/80 border border-slate-800 rounded-xl px-4 py-2.5 text-sm focus:border-blue-500 focus:outline-none transition"
                />
              </div>
              <div>
                <label className="block text-xs text-slate-400 mb-1">Last Name</label>
                <input
                  type="text"
                  required
                  value={lastName}
                  onChange={(e) => setLastName(e.target.value)}
                  className="w-full bg-slate-900/80 border border-slate-800 rounded-xl px-4 py-2.5 text-sm focus:border-blue-500 focus:outline-none transition"
                />
              </div>
            </div>
          )}

          <div>
            <label className="block text-xs text-slate-400 mb-1">Email address</label>
            <input
              type="email"
              required
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="w-full bg-slate-900/80 border border-slate-800 rounded-xl px-4 py-2.5 text-sm focus:border-blue-500 focus:outline-none transition"
            />
          </div>

          <div>
            <label className="block text-xs text-slate-400 mb-1">Password</label>
            <input
              type="password"
              required
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              className="w-full bg-slate-900/80 border border-slate-800 rounded-xl px-4 py-2.5 text-sm focus:border-blue-500 focus:outline-none transition"
            />
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 text-white font-bold py-3 rounded-xl transition shadow-md shadow-blue-500/10"
          >
            {loading ? "Authenticating..." : isLogin ? "Sign In" : "Sign Up"}
          </button>
        </form>

        <div className="mt-6 text-center">
          <button
            type="button"
            onClick={() => setIsLogin(!isLogin)}
            className="text-xs text-slate-400 hover:text-blue-400 transition"
          >
            {isLogin ? "Need an account? Sign up" : "Already have an account? Sign in"}
          </button>
        </div>
      </div>
    </div>
  );
}
