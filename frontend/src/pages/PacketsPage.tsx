import { useQuery } from "@tanstack/react-query";

import { DataTable } from "../components/DataTable";
import { api, Paginated } from "../services/api";

type Packet = {
  id: number;
  source_ip: string;
  destination_ip: string;
  protocol: string;
  destination_port?: number;
  packet_length: number;
  created_at: string;
};

export function PacketsPage() {
  const { data } = useQuery({
    queryKey: ["packets"],
    queryFn: async () => (await api.get<Paginated<Packet>>("/packets")).data
  });
  return (
    <div className="space-y-5">
      <h1 className="text-2xl font-semibold">Packets</h1>
      <DataTable
        rows={data?.items ?? []}
        empty="No packets captured."
        columns={[
          { key: "id", header: "ID", render: (row) => row.id },
          { key: "src", header: "Source", render: (row) => row.source_ip },
          { key: "dst", header: "Destination", render: (row) => row.destination_ip },
          { key: "protocol", header: "Protocol", render: (row) => row.protocol },
          { key: "port", header: "Port", render: (row) => row.destination_port ?? "-" },
          { key: "length", header: "Length", render: (row) => row.packet_length }
        ]}
      />
    </div>
  );
}
