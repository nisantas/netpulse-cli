from concurrent.futures import ThreadPoolExecutor, as_completed
import socket

COMMON_PORTS: tuple[int, ...] = (21, 22, 53, 80, 135, 139, 443, 445, 3389, 8080)


def check_port(ip: str, port: int, timeout: float = 0.4) -> int | None:
    """Belirtilen IP ve TCP portunun açık olup olmadığını kontrol eder."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            if sock.connect_ex((ip, port)) == 0:
                return port
    except OSError:
        pass
    return None


def scan_ports(
    ip: str,
    ports: list[int] | None = None,
    timeout: float = 0.4,
    max_workers: int = 50,
) -> list[int]:
    """Bir IP adresindeki portları iş parçacıklarıyla paralel tarar."""
    target_ports = ports if ports is not None else list(COMMON_PORTS)
    open_ports: list[int] = []

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = [executor.submit(check_port, ip, port, timeout) for port in target_ports]
        for future in as_completed(futures):
            try:
                result = future.result()
                if result is not None:
                    open_ports.append(result)
            except Exception:
                # Tek bir port hatası tüm taramayı durdurmasın
                continue

    return sorted(open_ports)


if __name__ == "__main__":
    test_ip = "192.168.1.1"
    found_ports = scan_ports(test_ip)
    print(f"{test_ip} açık portlar: {found_ports}")