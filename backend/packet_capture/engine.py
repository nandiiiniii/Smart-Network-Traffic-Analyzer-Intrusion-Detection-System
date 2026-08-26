import random
from datetime import datetime

try:
    import psutil
except ImportError:  # pragma: no cover
    psutil = None

from backend.schemas.packet import PacketCreate
from backend.schemas.settings import InterfaceRead


class PacketCaptureEngine:
    def __init__(self) -> None:
        self.status = "stopped"
        self.interface: str | None = None

    def list_interfaces(self) -> list[InterfaceRead]:
        if psutil is None:
            return [InterfaceRead(name="sim0", display_name="Simulated Interface", is_active=True)]
        stats = psutil.net_if_stats()
        addresses = psutil.net_if_addrs()
        interfaces: list[InterfaceRead] = []
        for name, stat in stats.items():
            ip_address = None
            mac_address = None
            for address in addresses.get(name, []):
                family = str(address.family)
                if "AF_INET" in family:
                    ip_address = address.address
                if "AF_LINK" in family or "AF_PACKET" in family:
                    mac_address = address.address
            interfaces.append(
                InterfaceRead(
                    name=name,
                    display_name=name,
                    mac_address=mac_address,
                    ip_address=ip_address,
                    is_active=stat.isup,
                    is_selected=name == self.interface,
                )
            )
        return interfaces

    def start(self, interface: str | None = None) -> dict[str, str]:
        self.interface = interface
        self.status = "running"
        return {"status": self.status, "interface": interface or "auto"}

    def pause(self) -> dict[str, str]:
        self.status = "paused"
        return {"status": self.status}

    def resume(self) -> dict[str, str]:
        self.status = "running"
        return {"status": self.status}

    def stop(self) -> dict[str, str]:
        self.status = "stopped"
        return {"status": self.status}

    def simulated_packets(self, limit: int, interface: str | None = None) -> list[PacketCreate]:
        protocols = ["TCP", "UDP", "ICMP", "DNS", "HTTP", "HTTPS", "ARP"]
        packets: list[PacketCreate] = []
        for index in range(limit):
            protocol = random.choice(protocols)
            destination_port = random.choice([22, 53, 80, 443, 3389, 8080])
            flags = (
                "S"
                if protocol == "TCP" and index % 7 == 0
                else "PA" if protocol == "TCP" else None
            )
            packets.append(
                PacketCreate(
                    timestamp=datetime.utcnow(),
                    source_ip=f"10.0.{random.randint(0, 8)}.{random.randint(2, 250)}",
                    destination_ip=f"172.16.{random.randint(0, 8)}.{random.randint(2, 250)}",
                    source_port=random.randint(1024, 65535) if protocol in {"TCP", "UDP", "HTTP", "HTTPS", "DNS"} else None,
                    destination_port=destination_port,
                    protocol=protocol,
                    ttl=random.randint(32, 128),
                    tcp_flags=flags,
                    packet_length=random.randint(64, 1500),
                    payload_size=random.randint(0, 1200),
                    interface=interface or self.interface or "sim0",
                    window_size=random.randint(1024, 65535) if protocol == "TCP" else None,
                )
            )
        return packets
