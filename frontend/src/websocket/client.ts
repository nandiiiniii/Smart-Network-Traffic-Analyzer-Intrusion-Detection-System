export type SocketEvent = {
  event: "packet" | "alert" | "traffic" | "prediction";
  data: Record<string, unknown>;
};

export function createLiveSocket(onMessage: (event: SocketEvent) => void): WebSocket {
  const wsBase = import.meta.env.VITE_WS_BASE_URL ?? "ws://localhost:8000/ws";
  const socket = new WebSocket(wsBase);
  socket.onmessage = (message) => onMessage(JSON.parse(message.data));
  socket.onopen = () => socket.send("connected");
  return socket;
}
