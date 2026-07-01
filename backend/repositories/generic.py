from sqlalchemy.ext.asyncio import AsyncSession

from backend.models.network_interface import NetworkInterface
from backend.models.prediction import Prediction
from backend.models.setting import SystemSetting
from backend.models.statistic import TrafficStatistic
from backend.repositories.base import AsyncRepository


class PredictionRepository(AsyncRepository[Prediction]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session, Prediction)


class StatisticRepository(AsyncRepository[TrafficStatistic]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session, TrafficStatistic)


class InterfaceRepository(AsyncRepository[NetworkInterface]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session, NetworkInterface)


class SettingRepository(AsyncRepository[SystemSetting]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session, SystemSetting)
