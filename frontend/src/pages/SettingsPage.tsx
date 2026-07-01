import { useQuery } from "@tanstack/react-query";

import { DataTable } from "../components/DataTable";
import { api } from "../services/api";

type NetworkInterface = { name: string; display_name: string; ip_address?: string; is_active: boolean };

export function SettingsPage() {
  const { data } = useQuery({
    queryKey: ["interfaces"],
    queryFn: async () => (await api.get<NetworkInterface[]>("/settings/interfaces")).data
  });
  return (
    <div className="space-y-5">
      <h1 className="text-2xl font-semibold">Settings</h1>
      <section className="rounded-md border border-slate-800 bg-slate-900 p-4">
        <h2 className="font-medium">Network Interfaces</h2>
        <div className="mt-4">
          <DataTable
            rows={data ?? []}
            empty="No interfaces detected."
            columns={[
              { key: "name", header: "Name", render: (row) => row.name },
              { key: "display", header: "Display", render: (row) => row.display_name },
              { key: "ip", header: "IP", render: (row) => row.ip_address ?? "-" },
              { key: "active", header: "Active", render: (row) => (row.is_active ? "Yes" : "No") }
            ]}
          />
        </div>
      </section>
    </div>
  );
}
