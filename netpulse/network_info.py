import ipaddress
import socket


def get_local_ip() -> str:
    """Aktif ağ bağlantısı üzerinden yerel IPv4 adresini bulur."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # Gerçek paket göndermeden hangi yerel arayüzün çıkacağını öğrenmek için
        sock.connect(("8.8.8.8", 80))
        return sock.getsockname()[0]
    finally:
        sock.close()


def get_subnet(local_ip: str, prefix: int = 24) -> ipaddress.IPv4Network:
    """Yerel IP ve ön ekten (varsayılan /24) IPv4 ağı üretir."""
    return ipaddress.ip_network(f"{local_ip}/{prefix}", strict=False)


if __name__ == "__main__":
    ip = get_local_ip()
    subnet = get_subnet(ip, 24)
    hosts = list(subnet.hosts())
    print(f"Yerel IP : {ip}")
    print(f"Alt Ağ   : {subnet}")
    print(f"Host Say : {len(hosts)}")