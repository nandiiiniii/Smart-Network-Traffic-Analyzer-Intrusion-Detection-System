# Architecture

SNTA-IDS follows Clean Architecture with clear API, service, repository, model, and infrastructure boundaries.

```mermaid
flowchart LR
  Browser["React Dashboard"] --> API["FastAPI /api/v1"]
  Browser --> WS["WebSocket /ws"]
  API --> Services["Service Layer"]
  Services --> Repos["Repositories"]
  Repos --> DB[("PostgreSQL")]
  Services --> Redis[("Redis Cache")]
  Services --> Capture["Packet Capture Engine"]
  Services --> Rules["Rule IDS"]
  Services --> ML["ML Engine"]
  Capture --> Processing["Packet Processing"]
  Processing --> Repos
  Rules --> Alerts["Alert Engine"]
  ML --> Predictions["Prediction Store"]
  Services --> WS
```

## ER Diagram

```mermaid
erDiagram
  USERS ||--o{ ALERTS : acknowledges
  PACKETS ||--o{ PREDICTIONS : produces
  TRAFFIC_STATISTICS }o--|| PACKETS : summarizes
  NETWORK_INTERFACES ||--o{ PACKETS : captures
  SYSTEM_SETTINGS ||--|| USERS : configures
```

## Sequence

```mermaid
sequenceDiagram
  participant Analyst
  participant Dashboard
  participant API
  participant Capture
  participant DB
  participant WS
  Analyst->>Dashboard: Start capture
  Dashboard->>API: POST /packets/capture
  API->>Capture: collect packets
  Capture->>API: structured packet data
  API->>DB: store packets
  API->>WS: broadcast packets
  WS->>Dashboard: live update
```
