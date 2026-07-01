import csv
from io import StringIO

from sqlalchemy.ext.asyncio import AsyncSession

from backend.intrusion_detection.rules import RuleBasedIDS
from backend.models.alert import AlertSeverity, AlertStatus
from backend.repositories.alert_repository import AlertRepository
from backend.repositories.packet_repository import PacketRepository
from backend.schemas.alert import AlertCreate, AlertRead, AlertUpdate
from backend.schemas.packet import PacketRead
from backend.websocket.manager import websocket_manager


class AlertService:
    def __init__(self, session: AsyncSession) -> None:
        self.alerts = AlertRepository(session)
        self.packets = PacketRepository(session)
        self.ids = RuleBasedIDS()

    async def create(self, data: AlertCreate) -> AlertRead:
        alert = await self.alerts.create(data.model_dump())
        alert_read = AlertRead.model_validate(alert)
        await websocket_manager.broadcast("alert", alert_read.model_dump(mode="json"))
        return alert_read

    async def analyze_recent_packets(self, minutes: int = 5) -> list[AlertRead]:
        packets = [PacketRead.model_validate(packet) for packet in await self.packets.recent(minutes=minutes)]
        created: list[AlertRead] = []
        for alert in self.ids.analyze(packets):
            created.append(await self.create(alert))
        return created

    async def list(
        self,
        page: int = 1,
        size: int = 50,
        search: str | None = None,
        severity: AlertSeverity | None = None,
        status: AlertStatus | None = None,
        unread: bool | None = None,
    ) -> tuple[list[AlertRead], int]:
        statement = self.alerts.filtered_statement(search, severity, status, unread)
        rows = await self.alerts.list(page=page, size=size, statement=statement)
        total = await self.alerts.count(statement)
        return [AlertRead.model_validate(row) for row in rows], total

    async def update(self, alert_id: int, data: AlertUpdate, user_id: int | None = None) -> AlertRead | None:
        alert = await self.alerts.get(alert_id)
        if alert is None:
            return None
        payload = data.model_dump(exclude_unset=True)
        if payload.get("status") == AlertStatus.resolved:
            payload["acknowledged_by"] = user_id
        return AlertRead.model_validate(await self.alerts.update(alert, payload))

    async def export_csv(self) -> str:
        rows, _ = await self.list(page=1, size=10000)
        output = StringIO()
        writer = csv.DictWriter(
            output,
            fieldnames=["id", "title", "severity", "status", "source_ip", "destination_ip", "created_at"],
        )
        writer.writeheader()
        for alert in rows:
            writer.writerow(
                {
                    "id": alert.id,
                    "title": alert.title,
                    "severity": alert.severity.value,
                    "status": alert.status.value,
                    "source_ip": alert.source_ip or "",
                    "destination_ip": alert.destination_ip or "",
                    "created_at": alert.created_at.isoformat(),
                }
            )
        return output.getvalue()
