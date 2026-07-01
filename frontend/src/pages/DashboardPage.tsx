import { useQuery } from "@tanstack/react-query";
import { Activity, Bell, Network, RadioTower } from "lucide-react";

import { TrafficCharts } from "../charts/TrafficCharts";
import { MetricCard } from "../components/MetricCard";
import { api } from "../services/api";

type TrafficSummary = {
  packets_per_second: number;
  bandwidth_bps: number;
  average_packet_size: number;
  active_connections: number;
  top_protocols: Array<{ name: string; value: number }>;
  timeline: Array<{ time: string; packets: number }>;
};

export function DashboardPage() {
  const { data } = useQuery({
    queryKey: ["traffic-summary"],
    queryFn: async () => (await api.get<TrafficSummary>("/traffic/summary")).data
  });
  const summary = data ?? {
    packets_per_second: 0,
    bandwidth_bps: 0,
    average_packet_size: 0,
    active_connections: 0,
    top_protocols: [],
    timeline: []
  };

  return (
    <div className="space-y-6">
      <header>
        <p className="text-sm text-cyan-300">Real-time Network Defense</p>
        <h1 className="mt-1 text-3xl font-semibold">Security Operations Dashboard</h1>
      </header>
      <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
        <MetricCard title="Packets/sec" value={summary.packets_per_second.toFixed(2)} detail="Rolling traffic rate" icon={RadioTower} />
        <MetricCard title="Bandwidth" value={`${(summary.bandwidth_bps / 1000).toFixed(1)} Kbps`} detail="Estimated throughput" icon={Activity} />
        <MetricCard title="Avg Packet" value={`${summary.average_packet_size.toFixed(0)} B`} detail="Mean packet size" icon={Network} />
        <MetricCard title="Connections" value={String(summary.active_connections)} detail="Active flow count" icon={Bell} />
      </div>
      <TrafficCharts timeline={summary.timeline} protocols={summary.top_protocols} />
    </div>
  );
}
