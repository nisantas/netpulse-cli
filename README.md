
# NetPulse CLI

[English](#english) | [Türkçe](#türkçe)

---

## English

A modular Python CLI tool for discovering devices on a local network, running concurrent TCP port scans, inspecting network interface information, and tracking scan history in JSON.

> **⚠️ Ethical Use Notice:** This tool is intended for authorized network auditing and educational purposes only. Do not scan networks you do not own or have explicit permission to test.

### Key Features

- **Local Network Discovery:** Identifies reachable hosts on the local network.
- **Concurrent TCP Port Scanning:** Checks open TCP ports across target hosts quickly using concurrency.
- **Network Info:** Displays local network and interface details.
- **State & History Tracking:** Saves and compares scan snapshots in `history.json` to spot changes over time.

### Installation

```bash
git clone https://github.com/nisantas/netpulse-cli.git
cd netpulse-cli
pip install -r requirements.txt
```

### Usage

```bash
python main.py --help
```

Example scan with custom ports and interval:

```bash
python main.py --ports 22,80,443 --interval 60 --history my_history.json
```

Sample output:

```text
--- Tarama Başladı | Yerel IP: 192.168.1.38 | Alt Ağ: 192.168.1.0/24 ---
  [192.168.1.1    ] MAC: e4-fb-5d-48-18-99 | Açık Portlar: 21, 53, 80, 443
  [192.168.1.21   ] MAC: 40-8c-4c-51-f0-e1 | Açık Portlar: yok

Değişiklik Özeti:
  Yeni eklenen cihaz : 2
  Çevrimdışı düşen   : 0
  Portu değişen      : 0
```

### Project Structure

```text
netpulse-cli/
├── netpulse/
│   ├── __init__.py
│   ├── discovery.py
│   ├── network_info.py
│   ├── port_scanner.py
│   └── tracker.py
├── main.py
├── history.example.json
├── requirements.txt
├── .gitignore
└── README.md
```

### License

MIT License. See [LICENSE](LICENSE) for details.

---

## Türkçe

Yerel ağdaki cihazları keşfeden, seçili hedeflerde açık TCP portlarını paralel tarayan, ağ bilgilerini gösteren ve tarama geçmişini JSON üzerinden takip eden modüler bir Python CLI aracı.

> **⚠️ Etik Kullanım Uyarısı:** Bu araç yalnızca yetkili ağ denetimi ve eğitim amaçlıdır. Sahibi olmadığınız veya test etmek için açık izniniz olmayan ağları taramayın.

### Öne Çıkan Özellikler

- **Yerel Ağ Keşfi:** Yerel ağdaki aktif/erişilebilir cihazları tespit eder.
- **Paralel TCP Port Taraması:** Hedef sistemlerde açık TCP portlarını eşzamanlı olarak tarar.
- **Ağ Bilgileri:** Yerel ağ ve arayüz bilgilerini görüntüler.
- **Durum ve Geçmiş Takibi:** Tarama sonuçlarını `history.json` üzerinde kaydederek zaman içindeki değişiklikleri izler.

### Kurulum

```bash
git clone https://github.com/nisantas/netpulse-cli.git
cd netpulse-cli
pip install -r requirements.txt
```

### Kullanım

```bash
python main.py --help
```

Özel portlar ve aralıkla örnek tarama:

```bash
python main.py --ports 22,80,443 --interval 60 --history my_history.json
```

Örnek çıktı:

```text
--- Tarama Başladı | Yerel IP: 192.168.1.38 | Alt Ağ: 192.168.1.0/24 ---
  [192.168.1.1    ] MAC: e4-fb-5d-48-18-99 | Açık Portlar: 21, 53, 80, 443
  [192.168.1.21   ] MAC: 40-8c-4c-51-f0-e1 | Açık Portlar: yok

Değişiklik Özeti:
  Yeni eklenen cihaz : 2
  Çevrimdışı düşen   : 0
  Portu değişen      : 0
```

### Proje Yapısı

```text
netpulse-cli/
├── netpulse/
│   ├── __init__.py
│   ├── discovery.py
│   ├── network_info.py
│   ├── port_scanner.py
│   └── tracker.py
├── main.py
├── history.example.json
├── requirements.txt
├── .gitignore
└── README.md
```

### Lisans

MIT Lisansı. Detaylar için [LICENSE](LICENSE) dosyasına bakın.
```

---

