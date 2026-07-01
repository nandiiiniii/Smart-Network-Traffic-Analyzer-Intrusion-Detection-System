import { Bar, BarChart, CartesianGrid, Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";

type TrafficChartsProps = {
  timeline: Array<{ time: string; packets: number }>;
  protocols: Array<{ name: string; value: number }>;
};

export function TrafficCharts({ timeline, protocols }: TrafficChartsProps) {
  return (
    <div className="grid gap-4 lg:grid-cols-2">
      <section className="rounded-md border border-slate-800 bg-slate-900/70 p-4">
        <h2 className="text-sm font-medium text-slate-200">Traffic Timeline</h2>
        <div className="mt-4 h-64">
          <ResponsiveContainer width="100%" height="100%">
            <LineChart data={timeline}>
              <CartesianGrid stroke="#1e293b" />
              <XAxis dataKey="time" stroke="#94a3b8" tick={{ fontSize: 11 }} />
              <YAxis stroke="#94a3b8" />
              <Tooltip contentStyle={{ background: "#020617", border: "1px solid #1e293b" }} />
              <Line type="monotone" dataKey="packets" stroke="#22d3ee" strokeWidth={2} dot={false} />
            </LineChart>
          </ResponsiveContainer>
        </div>
      </section>
      <section className="rounded-md border border-slate-800 bg-slate-900/70 p-4">
        <h2 className="text-sm font-medium text-slate-200">Protocol Distribution</h2>
        <div className="mt-4 h-64">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={protocols}>
              <CartesianGrid stroke="#1e293b" />
              <XAxis dataKey="name" stroke="#94a3b8" />
              <YAxis stroke="#94a3b8" />
              <Tooltip contentStyle={{ background: "#020617", border: "1px solid #1e293b" }} />
              <Bar dataKey="value" fill="#38bdf8" radius={[4, 4, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </section>
    </div>
  );
}
