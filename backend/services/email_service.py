from loguru import logger


class EmailNotificationService:
    def send_alert_notification(self, recipient: str, subject: str, body: str) -> None:
        logger.info("Email notification queued for {}: {}", recipient, subject)
