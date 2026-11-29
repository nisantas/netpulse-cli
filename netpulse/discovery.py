import re
import subprocess


def parse_arp_output(output: str, subnet_prefix: str = "192.168.1.") -> list[dict]:
    """'arp -a' çıktısından belirtilen alt ağa ait IP ve MAC adreslerini ayıklar."""
    devices: list[dict] = []
    seen_ips: set[str] = set()

    # Örnek satır:   192.168.1.1           d4-6a-6a-11-22-33     dynamic
    pattern = re.compile(r"(\d+\.\d+\.\d+\.\d+)\s+([0-9a-fA-F]{2}(?:-[0-9a-fA-F]{2}){5})")

    for line in output.splitlines():
        match = pattern.search(line)
        if not match:
            continue

        ip_addr, mac_addr = match.group(1), match.group(2).lower()
        if ip_addr.startswith(subnet_prefix) and ip_addr not in seen_ips:
            seen_ips.add(ip_addr)
            devices.append({"ip": ip_addr, "mac": mac_addr})

    return devices


def discover_devices(subnet_prefix: str = "192.168.1.") -> list[dict]:
    """Windows ARP tablosunu okuyarak aktif/kayıtlı cihazları döndürür."""
    result = subprocess.run(
        ["arp", "-a"],
        capture_output=True,
        text=True,
        encoding="cp857",
        errors="replace",
        check=False,
    )
    return parse_arp_output(result.stdout, subnet_prefix=subnet_prefix)


if __name__ == "__main__":
    found = discover_devices()
    print(f"Bulunan cihaz sayısı: {len(found)}")
    for dev in found:
        print(f"IP: {dev['ip']:<15} MAC: {dev['mac']}")