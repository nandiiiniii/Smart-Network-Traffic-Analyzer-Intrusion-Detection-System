import { Download } from "lucide-react";

import { api } from "../services/api";

export function ReportsPage() {
  const download = (period: string, type: "csv" | "pdf" | "xlsx") => {
    window.location.href = `${api.defaults.baseURL}/reports/${period}.${type}`;
  };
  return (
    <div className="space-y-5">
      <h1 className="text-2xl font-semibold">Reports</h1>
      {["daily", "weekly", "monthly"].map((period) => (
        <section key={period} className="flex items-center justify-between rounded-md border border-slate-800 bg-slate-900 p-4">
          <div>
            <p className="font-medium capitalize">{period} Report</p>
            <p className="text-sm text-slate-500">Traffic and attack summary export.</p>
          </div>
          <div className="flex gap-2">
            <button onClick={() => download(period, "csv")} className="inline-flex items-center gap-2 rounded-md border border-slate-700 px-3 py-2 text-sm">
              <Download className="h-4 w-4" /> CSV
            </button>
            <button onClick={() => download(period, "pdf")} className="inline-flex items-center gap-2 rounded-md border border-slate-700 px-3 py-2 text-sm">
              <Download className="h-4 w-4" /> PDF
            </button>
            <button onClick={() => download(period, "xlsx")} className="inline-flex items-center gap-2 rounded-md border border-slate-700 px-3 py-2 text-sm">
              <Download className="h-4 w-4" /> Excel
            </button>
          </div>
        </section>
      ))}
    </div>
  );
}
