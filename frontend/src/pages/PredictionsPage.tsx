import { FormEvent, useState } from "react";

import { api } from "../services/api";

export function PredictionsPage() {
  const [result, setResult] = useState<string>("No prediction yet.");

  async function submit(event: FormEvent) {
    event.preventDefault();
    const { data } = await api.post("/predictions", {
      features: {
        packet_length: 1200,
        payload_size: 900,
        ttl: 64,
        destination_port: 443,
        bytes_per_flow: 10000,
        packets_per_flow: 12,
        flow_duration: 2.5
      }
    });
    setResult(`${data.label} (${Math.round(data.confidence * 100)}%)`);
  }

  return (
    <div className="space-y-5">
      <h1 className="text-2xl font-semibold">ML Predictions</h1>
      <form onSubmit={submit} className="rounded-md border border-slate-800 bg-slate-900 p-4">
        <p className="text-sm text-slate-400">Run a sample real-time inference request against the ML IDS service.</p>
        <button className="mt-4 rounded-md bg-cyan-400 px-3 py-2 text-sm font-medium text-slate-950">Predict Sample Flow</button>
      </form>
      <section className="rounded-md border border-slate-800 bg-slate-900 p-4 text-slate-200">{result}</section>
    </div>
  );
}
