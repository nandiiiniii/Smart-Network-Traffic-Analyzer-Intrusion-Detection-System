from datetime import datetime

from backend.intrusion_detection.rules import RuleBasedIDS
from backend.schemas.packet import PacketRead


def packet(index: int) -> PacketRead:
    return PacketRead(
        id=index,
        timestamp=datetime.utcnow(),
        source_ip="10.0.0.5",
        destination_ip="172.16.0.10",
        source_port=40000 + index,
        destination_port=80,
        protocol="TCP",
        ttl=64,
        tcp_flags="S",
        packet_length=128,
        payload_size=0,
        created_at=datetime.utcnow(),
    )


def test_syn_flood_rule_creates_alert() -> None:
    alerts = RuleBasedIDS().analyze([packet(index) for index in range(35)])

    assert any(alert.rule_name == "SYN Flood" for alert in alerts)
