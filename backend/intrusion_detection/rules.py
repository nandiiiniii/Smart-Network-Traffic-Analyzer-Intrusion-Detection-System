from collections import Counter, defaultdict

from backend.models.alert import AlertSeverity
from backend.schemas.alert import AlertCreate
from backend.schemas.packet import PacketRead


class RuleBasedIDS:
    def analyze(self, packets: list[PacketRead]) -> list[AlertCreate]:
        alerts: list[AlertCreate] = []
        alerts.extend(self._detect_floods(packets))
        alerts.extend(self._detect_port_scans(packets))
        alerts.extend(self._detect_bruteforce(packets))
        alerts.extend(self._detect_abnormal_size(packets))
        alerts.extend(self._detect_blacklist(packets, {"185.220.101.1", "45.9.148.99"}))
        return alerts

    def _detect_floods(self, packets: list[PacketRead]) -> list[AlertCreate]:
        alerts: list[AlertCreate] = []
        counters = Counter((p.source_ip, p.protocol, p.tcp_flags or "") for p in packets)
        thresholds = {"TCP": 50, "UDP": 60, "ICMP": 40, "DNS": 50, "HTTP": 70}
        for (source_ip, protocol, flags), count in counters.items():
            is_syn = protocol == "TCP" and "S" in flags and "A" not in flags
            threshold = 30 if is_syn else thresholds.get(protocol, 1000)
            if count >= threshold:
                rule = "SYN Flood" if is_syn else f"{protocol} Flood"
                alerts.append(
                    AlertCreate(
                        title=f"{rule} detected",
                        description=f"{count} {protocol} packets observed from {source_ip}.",
 severity=(
                            AlertSeverity.critical
                            if count > threshold * 2
                            else AlertSeverity.high
                        ),                        rule_name=rule,
                        source_ip=source_ip,
                    )
                )
        return alerts

    def _detect_port_scans(self, packets: list[PacketRead]) -> list[AlertCreate]:
        ports_by_source: defaultdict[str, set[int]] = defaultdict(set)
        for packet in packets:
            if packet.destination_port:
                ports_by_source[packet.source_ip].add(packet.destination_port)
        return [
            AlertCreate(
                title="Port scan detected",
                description=f"{source_ip} touched {len(ports)} destination ports.",
                severity=AlertSeverity.high,
                rule_name="Port Scan",
                source_ip=source_ip,
            )
            for source_ip, ports in ports_by_source.items()
            if len(ports) >= 15
        ]

    def _detect_bruteforce(self, packets: list[PacketRead]) -> list[AlertCreate]:
        alerts: list[AlertCreate] = []
        for port, name in [(22, "SSH Brute Force"), (21, "FTP Brute Force")]:
            counts = Counter(p.source_ip for p in packets if p.destination_port == port)
            for source_ip, count in counts.items():
                if count >= 20:
                    alerts.append(
                        AlertCreate(
                            title=f"{name} suspected",
                            description=f"{count} connections to port {port} from {source_ip}.",
                            severity=AlertSeverity.high,
                            rule_name=name,
                            source_ip=source_ip,
                        )
                    )
        return alerts

    def _detect_abnormal_size(self, packets: list[PacketRead]) -> list[AlertCreate]:
        return [
            AlertCreate(
                title="Abnormal packet size",
                description=f"Packet {packet.id} has length {packet.packet_length}.",
                severity=AlertSeverity.medium,
                rule_name="Abnormal Packet Size",
                source_ip=packet.source_ip,
                destination_ip=packet.destination_ip,
            )
            for packet in packets
            if packet.packet_length > 9000
        ]

def _detect_blacklist(
        self, packets: list[PacketRead], blacklist: set[str]
    ) -> list[AlertCreate]:        seen = {p.source_ip for p in packets if p.source_ip in blacklist}
        return [
            AlertCreate(
                title="Blacklisted IP observed",
                description=f"Traffic from blacklisted IP {source_ip}.",
                severity=AlertSeverity.critical,
                rule_name="Blacklisted IP",
                source_ip=source_ip,
            )
            for source_ip in seen
        ]
