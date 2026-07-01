import { useEffect, useState } from "react";
import { Play, Square } from "lucide-react";

import { DataTable } from "../components/DataTable";
import { api } from "../services/api";
import { createLiveSocket, SocketEvent } from "../websocket/client";

type LivePacket = { source_ip?: string; destination_ip?: string; protocol?: string; packet_length?: number };

export function LiveTrafficPage() {
  const [events, setEvents] = useState<LivePacket[]>([]);
  useEffect(() => {
    const socket = createLiveSocket((event: SocketEvent) => {
      if (event.event === "packet") {
        setEvents((current) => [event.data as LivePacket, ...current].slice(0, 50));
      }
    });
    return () => socket.close();
  }, []);

  async function startCapture() {
    const { data } = await api.post<LivePacket[]>("/packets/capture", { limit: 25, simulate: true });
    setEvents((current) => [...data, ...current].slice(0, 50));
  }

  return (
    <div className="space-y-5">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <h1 className="text-2xl font-semibold">Live Traffic</h1>
          <p className="text-sm text-slate-500">WebSocket packet stream with capture controls.</p>
        </div>
        <div className="flex gap-2">
          <button onClick={startCapture} className="inline-flex items-center gap-2 rounded-md bg-cyan-400 px-3 py-2 text-sm font-medium text-slate-950">
            <Play className="h-4 w-4" /> Start
          </button>
          <button onClick={() => api.post("/packets/capture/stop")} className="inline-flex items-center gap-2 rounded-md border border-slate-700 px-3 py-2 text-sm text-slate-200">
            <Square className="h-4 w-4" /> Stop
          </button>
        </div>
      </div>
      <DataTable
        rows={events}
        empty="No live packets yet."
        columns={[
          { key: "src", header: "Source", render: (row) => row.source_ip ?? "-" },
          { key: "dst", header: "Destination", render: (row) => row.destination_ip ?? "-" },
          { key: "protocol", header: "Protocol", render: (row) => row.protocol ?? "-" },
          { key: "length", header: "Length", render: (row) => row.packet_length ?? 0 }
        ]}
      />
    </div>
  );
}
