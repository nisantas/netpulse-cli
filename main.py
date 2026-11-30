import argparse
import time

from netpulse.discovery import discover_devices
from netpulse.network_info import get_local_ip, get_subnet
from netpulse.port_scanner import scan_ports
from netpulse.tracker import record_scan


def is_real_device(device: dict, local_ip: str) -> bool:
    """Broadcast ve yayın MAC kayıtlarını filtreleyip gerçek cihazları ayıklar."""
    ip = device["ip"]
    mac = device["mac"].lower()
    if mac == "ff-ff-ff-ff-ff-ff" or ip.endswith(".255"):
        return False
    return ip != local_ip


def run_once(ports: list[int] | None, history_file: str) -> None:
    local_ip = get_local_ip()
    subnet = get_subnet(local_ip, 24)
    prefix = ".".join(str(subnet.network_address).split(".")[:3]) + "."

    print(f"\n--- Tarama Başladı | Yerel IP: {local_ip} | Alt Ağ: {subnet} ---")

    try:
        raw_devices = discover_devices(subnet_prefix=prefix)
        devices = [d for d in raw_devices if is_real_device(d, local_ip)]

        enriched_devices = []
        for dev in devices:
            open_ports = scan_ports(dev["ip"], ports=ports)
            enriched = {
                "ip": dev["ip"],
                "mac": dev["mac"],
                "open_ports": open_ports,
            }
            enriched_devices.append(enriched)
            port_str = ", ".join(map(str, open_ports)) if open_ports else "yok"
            print(f"  [{dev['ip']:<15}] MAC: {dev['mac']} | Açık Portlar: {port_str}")

        diff = record_scan(enriched_devices, history_file=history_file)
        print("\nDeğişiklik Özeti:")
        print(f"  Yeni eklenen cihaz : {len(diff['joined'])}")
        print(f"  Çevrimdışı düşen   : {len(diff['left'])}")
        print(f"  Portu değişen      : {len(diff['port_changes'])}")
    except Exception as exc:
        print(f"[Hata] Tarama sırasında bir sorun oluştu: {exc}")


def parse_ports_arg(ports_str: str | None) -> list[int] | None:
    if not ports_str:
        return None
    ports = []
    for p in ports_str.split(","):
        p = p.strip()
        if p.isdigit():
            port = int(p)
            if 0 < port <= 65535:
                ports.append(port)
    return ports or None


def main() -> None:
    parser = argparse.ArgumentParser(description="NetPulse CLI - Yerel Ağ Envanter ve İzleme Aracı")
    parser.add_argument("--ports", type=str, default=None, help="Virgülle ayrılmış portlar (örn: 22,80,443)")
    parser.add_argument("--interval", type=int, default=0, help="Sürekli izleme aralığı (saniye; 0 = tek sefer)")
    parser.add_argument("--history", type=str, default="history.json", help="Geçmiş kayıt dosyası")
    args = parser.parse_args()

    ports = parse_ports_arg(args.ports)

    if args.interval > 0:
        print(f"Sürekli izleme modu aktif (her {args.interval} saniyede bir). Durdurmak için Ctrl+C.")
        try:
            while True:
                run_once(ports=ports, history_file=args.history)
                time.sleep(args.interval)
        except KeyboardInterrupt:
            print("\nİzleme durduruldu.")
    else:
        run_once(ports=ports, history_file=args.history)


if __name__ == "__main__":
    main()