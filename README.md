# NetPulse CLI

[English](#english) | [Türkçe](#türkçe)

---

## English

A modular Python CLI tool for discovering devices on a local network, running concurrent TCP port scans, inspecting network interface information, and tracking scan history in JSON.

### Key Features

- **Local Network Discovery:** Identifies reachable hosts on the local network.
- **Concurrent TCP Port Scanning:** Checks open TCP ports across target hosts quickly using concurrency.
- **Network Info:** Displays local network and interface details.
- **State & History Tracking:** Saves and compares scan snapshots in `history.json` to spot changes over time.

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
├── history.json
├── requirements.txt
└── README.md
```

### Usage

```bash
python main.py --help
```

---

## Türkçe

Yerel ağdaki cihazları keşfeden, seçili hedeflerde açık TCP portlarını paralel tarayan, ağ bilgilerini gösteren ve tarama geçmişini JSON üzerinden takip eden modüler bir Python CLI aracı.

### Öne Çıkan Özellikler

- **Yerel Ağ Keşfi:** Yerel ağdaki aktif/erişilebilir cihazları tespit eder.
- **Paralel TCP Port Taraması:** Hedef sistemlerde açık TCP portlarını eşzamanlı olarak tarar.
- **Ağ Bilgileri:** Yerel ağ ve arayüz bilgilerini görüntüler.
- **Durum ve Geçmiş Takibi:** Tarama sonuçlarını `history.json` üzerinde kaydederek zaman içindeki değişiklikleri izler.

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
├── history.json
├── requirements.txt
└── README.md
```

### Kullanım

```bash
python main.py --help
```