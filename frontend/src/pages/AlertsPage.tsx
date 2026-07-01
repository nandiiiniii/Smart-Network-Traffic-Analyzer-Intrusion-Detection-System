import { useQuery } from "@tanstack/react-query";

import { DataTable } from "../components/DataTable";
import { api, Paginated } from "../services/api";

type Alert = { id: number; title: string; severity: string; status: string; source_ip?: string; created_at: string };

export function AlertsPage() {
  const { data, refetch } = useQuery({
    queryKey: ["alerts"],
    queryFn: async () => (await api.get<Paginated<Alert>>("/alerts")).data
  });
  return (
    <div className="space-y-5">
      <div className="flex items-center justify-between gap-3">
        <h1 className="text-2xl font-semibold">Alerts</h1>
        <button onClick={() => api.post("/alerts/analyze").then(() => refetch())} className="rounded-md bg-cyan-400 px-3 py-2 text-sm font-medium text-slate-950">
          Analyze Recent Traffic
        </button>
      </div>
      <DataTable
        rows={data?.items ?? []}
        empty="No alerts found."
        columns={[
          { key: "id", header: "ID", render: (row) => row.id },
          { key: "title", header: "Title", render: (row) => row.title },
          { key: "severity", header: "Severity", render: (row) => <span className="rounded bg-cyan-400/10 px-2 py-1 text-cyan-200">{row.severity}</span> },
          { key: "status", header: "Status", render: (row) => row.status },
          { key: "source", header: "Source IP", render: (row) => row.source_ip ?? "-" }
        ]}
      />
    </div>
  );
}
