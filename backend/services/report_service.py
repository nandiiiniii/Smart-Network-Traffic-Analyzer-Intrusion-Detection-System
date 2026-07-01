import csv
from io import BytesIO, StringIO

from sqlalchemy.ext.asyncio import AsyncSession

from backend.services.alert_service import AlertService
from backend.services.traffic_service import TrafficService


class ReportService:
    def __init__(self, session: AsyncSession) -> None:
        self.traffic = TrafficService(session)
        self.alerts = AlertService(session)

    async def summary(self, period: str) -> dict:
        minutes = {"daily": 1440, "weekly": 10080, "monthly": 43200}.get(period, 1440)
        traffic = await self.traffic.summarize(minutes=minutes)
        alerts, total_alerts = await self.alerts.list(page=1, size=1000)
        severity_counts: dict[str, int] = {}
        for alert in alerts:
            severity_counts[alert.severity.value] = severity_counts.get(alert.severity.value, 0) + 1
        return {
            "period": period,
            "traffic": traffic.model_dump(),
            "attack_summary": severity_counts,
            "total_alerts": total_alerts,
        }

    async def csv(self, period: str) -> str:
        report = await self.summary(period)
        output = StringIO()
        writer = csv.writer(output)
        writer.writerow(["metric", "value"])
        writer.writerow(["period", report["period"]])
        writer.writerow(["total_alerts", report["total_alerts"]])
        for key, value in report["traffic"].items():
            writer.writerow([key, value])
        return output.getvalue()

    async def pdf_bytes(self, period: str) -> bytes:
        report = await self.summary(period)
        text = f"SNTA-IDS {period} report - Total alerts: {report['total_alerts']}"
        content = (
            "%PDF-1.4\n"
            "1 0 obj << /Type /Catalog /Pages 2 0 R >> endobj\n"
            "2 0 obj << /Type /Pages /Kids [3 0 R] /Count 1 >> endobj\n"
            "3 0 obj << /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] "
            "/Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >> endobj\n"
            f"4 0 obj << /Length {len(text) + 48} >> stream\nBT /F1 16 Tf 72 720 Td ({text}) Tj ET\nendstream endobj\n"
            "5 0 obj << /Type /Font /Subtype /Type1 /BaseFont /Helvetica >> endobj\n"
            "trailer << /Root 1 0 R >>\n%%EOF\n"
        )
        return BytesIO(content.encode("utf-8")).getvalue()

    async def excel_bytes(self, period: str) -> bytes:
        return (await self.csv(period)).encode("utf-8")
