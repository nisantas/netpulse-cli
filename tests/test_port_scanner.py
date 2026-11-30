from netpulse.port_scanner import scan_ports

def test_scan_ports_returns_list():
    # Gerçek bir ağa çıkmamak için geçersiz bir IP veya localhost kullanıyoruz.
    # 127.0.0.1 üzerinde 1 saniye timeout ile taranacak (kapalı portlar dönecek)
    result = scan_ports("127.0.0.1", ports=[9999], timeout=0.1)
    
    assert isinstance(result, list)
    # 9999 portu büyük ihtimalle kapalı olacağı için liste boş döner
    assert 9999 not in result