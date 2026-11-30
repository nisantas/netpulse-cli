import platform
import re
import subprocess


def parse_arp_output(output: str, subnet_prefix: str = "192.168.1.") -> list[dict]:
    """'arp -a' çıktısından belirtilen alt ağa ait IP ve MAC adreslerini ayıklar."""
    devices: list[dict] = []
    seen_ips: set[str] = set()

    # Windows: xx-xx-xx-xx-xx-xx, Linux/macOS: xx:xx:xx:xx:xx:xx
    pattern = re.compile(r"(\d+\.\d+\.\d+\.\d+)\s+([0-9a-fA-F]{2}(?:[-:][0-9a-fA-F]{2}){5})")

    for line in output.splitlines():
        match = pattern.search(line)
        if not match:
            continue

        ip_addr, mac_addr = match.group(1), match.group(2).lower().replace(":", "-")
        if ip_addr.startswith(subnet_prefix) and ip_addr not in seen_ips:
            seen_ips.add(ip_addr)
            devices.append({"ip": ip_addr, "mac": mac_addr})

    return devices


def discover_devices(subnet_prefix: str = "192.168.1.", timeout: float = 10.0) -> list[dict]:
    """İşletim sistemine göre ARP tablosunu okuyarak aktif/kayıtlı cihazları döndürür."""
    system = platform.system()
    if system == "Windows":
        cmd = ["arp", "-a"]
        encoding = "cp857"
    else:
        cmd = ["arp", "-an"]
        encoding = "utf-8"

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding=encoding,
            errors="replace",
            check=False,
            timeout=timeout,
        )
    except (subprocess.TimeoutExpired, FileNotFoundError) as exc:
        print(f"[Uyarı] ARP komutu çalıştırılamadı: {exc}")
        return []

    if result.returncode != 0 or not result.stdout.strip():
        print(f"[Uyarı] ARP çıktısı alınamadı (kod: {result.returncode}).")
        return []

    return parse_arp_output(result.stdout, subnet_prefix=subnet_prefix)


if __name__ == "__main__":
    found = discover_devices()
    print(f"Bulunan cihaz sayısı: {len(found)}")
    for dev in found:
        print(f"IP: {dev['ip']:<15} MAC: {dev['mac']}")