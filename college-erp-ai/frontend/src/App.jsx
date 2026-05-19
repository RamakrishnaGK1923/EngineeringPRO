import { useMemo, useState } from "react";
import { BarChart3, Bot, BriefcaseBusiness, ChevronRight, GraduationCap, LayoutDashboard, Percent, Sparkles, UsersRound } from "lucide-react";
import Dashboard from "./pages/Dashboard.jsx";
import Students from "./pages/Students.jsx";
import Professors from "./pages/Professors.jsx";
import Placements from "./pages/Placements.jsx";
import Analytics from "./pages/Analytics.jsx";
import Assistant from "./pages/Assistant.jsx";
import Attendance from "./pages/Attendance.jsx";

const pages = [
  { id: "dashboard", label: "Dashboard", icon: LayoutDashboard, component: Dashboard },
  { id: "students", label: "Students", icon: GraduationCap, component: Students },
  { id: "professors", label: "Professors", icon: UsersRound, component: Professors },
  { id: "placements", label: "Placements", icon: BriefcaseBusiness, component: Placements },
  { id: "analytics", label: "Analytics", icon: BarChart3, component: Analytics },
  { id: "attendance", label: "Attendance", icon: Percent, component: Attendance },
  { id: "assistant", label: "AI Assistant", icon: Bot, component: Assistant }
];

export default function App() {
  const [active, setActive] = useState("dashboard");
  const ActivePage = useMemo(() => pages.find((page) => page.id === active)?.component ?? Dashboard, [active]);

  return (
    <div className="app-shell min-h-screen lg:flex">
      <aside className="border-b border-line bg-white/95 backdrop-blur lg:fixed lg:inset-y-0 lg:w-72 lg:border-b-0 lg:border-r">
        <div className="flex h-20 items-center gap-3 border-b border-line px-5">
          <div className="grid h-12 w-12 place-items-center rounded bg-ink text-white shadow-lg shadow-slate-300">
            <Bot size={20} />
          </div>
          <div>
            <p className="text-base font-semibold text-ink">College ERP AI</p>
            <p className="text-xs font-medium text-teal">Academic command center</p>
          </div>
        </div>
        <div className="mx-4 mt-4 rounded border border-line bg-mist p-3">
          <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wide text-slate-500">
            <Sparkles size={14} />
            Live ERP
          </div>
          <p className="mt-2 text-sm leading-5 text-slate-600">Students, faculty, placements, analytics, and AI insights from PostgreSQL.</p>
        </div>
        <nav className="flex gap-2 overflow-x-auto p-3 lg:block lg:space-y-1 lg:p-4">
          {pages.map((page) => {
            const Icon = page.icon;
            const selected = active === page.id;
            return (
              <button
                key={page.id}
                onClick={() => setActive(page.id)}
                className={`group flex min-w-max items-center justify-between gap-3 rounded px-3 py-3 text-sm font-semibold transition lg:w-full ${
                  selected ? "bg-ink text-white shadow-md shadow-slate-300" : "text-slate-600 hover:bg-mist hover:text-ink"
                }`}
              >
                <span className="flex items-center gap-3">
                  <Icon size={18} />
                  {page.label}
                </span>
                <ChevronRight className={selected ? "opacity-100" : "opacity-0 group-hover:opacity-60"} size={16} />
              </button>
            );
          })}
        </nav>
      </aside>
      <main className="w-full lg:pl-72">
        <ActivePage />
      </main>
    </div>
  );
}
