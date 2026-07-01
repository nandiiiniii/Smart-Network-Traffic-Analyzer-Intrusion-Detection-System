import { Activity, Bell, Brain, Gauge, LayoutDashboard, LogOut, RadioTower, ScrollText, Settings, Table2 } from "lucide-react";
import { NavLink, Outlet } from "react-router-dom";

import { useAuth } from "../context/AuthContext";

const links = [
  { to: "/", label: "Dashboard", icon: LayoutDashboard },
  { to: "/traffic", label: "Live Traffic", icon: RadioTower },
  { to: "/packets", label: "Packets", icon: Table2 },
  { to: "/alerts", label: "Alerts", icon: Bell },
  { to: "/statistics", label: "Statistics", icon: Gauge },
  { to: "/predictions", label: "Predictions", icon: Brain },
  { to: "/reports", label: "Reports", icon: ScrollText },
  { to: "/settings", label: "Settings", icon: Settings }
];

export function AppLayout() {
  const { logout } = useAuth();
  return (
    <div className="min-h-screen bg-slate-950 text-slate-100">
      <aside className="fixed inset-y-0 left-0 hidden w-64 border-r border-slate-800 bg-slate-950 p-4 lg:block">
        <div className="flex items-center gap-3 px-2">
          <Activity className="h-7 w-7 text-cyan-300" />
          <div>
            <p className="font-semibold">SNTA-IDS</p>
            <p className="text-xs text-slate-500">Enterprise Console</p>
          </div>
        </div>
        <nav className="mt-8 space-y-1">
          {links.map(({ to, label, icon: Icon }) => (
            <NavLink
              key={to}
              to={to}
              className={({ isActive }) =>
                `flex items-center gap-3 rounded-md px-3 py-2 text-sm ${
                  isActive ? "bg-cyan-400/10 text-cyan-200" : "text-slate-400 hover:bg-slate-900 hover:text-white"
                }`
              }
            >
              <Icon className="h-4 w-4" />
              {label}
            </NavLink>
          ))}
        </nav>
        <button
          type="button"
          onClick={logout}
          className="absolute bottom-4 left-4 right-4 flex items-center gap-3 rounded-md px-3 py-2 text-sm text-slate-400 hover:bg-slate-900 hover:text-white"
        >
          <LogOut className="h-4 w-4" />
          Logout
        </button>
      </aside>
      <main className="lg:pl-64">
        <div className="mx-auto max-w-7xl px-4 py-6 sm:px-6 lg:px-8">
          <Outlet />
        </div>
      </main>
    </div>
  );
}
