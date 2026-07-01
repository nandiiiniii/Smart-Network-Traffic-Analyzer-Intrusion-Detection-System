from fastapi import APIRouter, Depends, Response
from sqlalchemy.ext.asyncio import AsyncSession

from backend.auth.dependencies import require_roles
from backend.database.session import get_db_session
from backend.models.user import UserRole
from backend.services.report_service import ReportService

router = APIRouter(prefix="/reports", tags=["Reports"])


@router.get("/{period}")
async def report(
    period: str,
    session: AsyncSession = Depends(get_db_session),
    _=Depends(require_roles(UserRole.admin, UserRole.analyst, UserRole.viewer)),
) -> dict:
    return await ReportService(session).summary(period)


@router.get("/{period}.csv")
async def report_csv(
    period: str,
    session: AsyncSession = Depends(get_db_session),
    _=Depends(require_roles(UserRole.admin, UserRole.analyst)),
) -> Response:
    return Response(
        content=await ReportService(session).csv(period),
        media_type="text/csv",
        headers={"Content-Disposition": f"attachment; filename={period}-report.csv"},
    )


@router.get("/{period}.pdf")
async def report_pdf(
    period: str,
    session: AsyncSession = Depends(get_db_session),
    _=Depends(require_roles(UserRole.admin, UserRole.analyst)),
) -> Response:
    return Response(
        content=await ReportService(session).pdf_bytes(period),
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename={period}-report.pdf"},
    )


@router.get("/{period}.xlsx")
async def report_excel(
    period: str,
    session: AsyncSession = Depends(get_db_session),
    _=Depends(require_roles(UserRole.admin, UserRole.analyst)),
) -> Response:
    return Response(
        content=await ReportService(session).excel_bytes(period),
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f"attachment; filename={period}-report.xlsx"},
    )
