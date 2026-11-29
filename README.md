```markdown
# NetPulse CLI

Yerel ağdaki cihazları keşfeden, seçili cihazlarda açık TCP portlarını paralel tarayan ve tarama geçmişini JSON formatında kaydederek cihaz/port değişikliklerini raporlayan modüler Python komut satırı aracı.

## Neler Yapıyor?

* **Yerel Ağ & Alt Ağ Tespiti (`netpulse/network_info.py`):** Aktif ağ arayüzü üzerinden yerel IPv4 adresini ve `/24` alt ağ bilgisini (`ipaddress` modülü ile) belirler.
* **Cihaz Keşfi (`netpulse/discovery.py`):** Sistem ARP tablosunu (`arp -a`) okuyup hedef alt ağa ait IP ve MAC adreslerini ayrıştırır; broadcast (`ff-ff-ff-ff-ff-ff` ve `.255`) kayıtlarını filtreler.
* **Paralel TCP Port Tarama (`netpulse/port_scanner.py`):** `socket` ve `ThreadPoolExecutor` kullanarak belirlenen TCP portlarını eşzamanlı ve zaman aşımı (`timeout`) kontrollü tarar.
* **Durum Takibi & Geçmiş Kaydı (`netpulse/tracker.py`):** Her taramayı zaman damgasıyla kaydeder; önceki taramayla kıyaslayarak yeni bağlanan cihazları, çevrimdışı düşenleri ve port değişimlerini raporlar.
* **CLI Arayüzü (`main.py`):** `argparse` ile özel port listesi (`--ports`), sürekli izleme aralığı (`--interval`) ve kayıt dosyası (`--history`) seçenekleri sunar.

## Proje Yapısı

```text
netpulse-cli/
├── netpulse/
│   ├── __init__.py
│   ├── network_info.py
│   ├── discovery.py
│   ├── port_scanner.py
   └── tracker.py
├── main.py
├── history.json
├── requirements.txt
└── README.md

```

## Kullanım

Tek seferlik tarama:

```bash
python main.py

```

Belirli portları tarama:

```bash
python main.py --ports 21,22,53,80,443,8080

```

Belirli aralıklarla (örneğin 30 saniyede bir) izleme:

```bash
python main.py --interval 30

```

## Teknik Notlar & Öğrenilenler

* **ARP Tablosu vs. Aktif Keşif:** `arp -a` yalnızca işletim sisteminin ARP önbelleğinde yer alan kayıtları getirir. Henüz paket alışverişi yapılmamış cihazları da yakalamak için tarama öncesinde hafif bir ping/ARP yoklaması eklemek sonraki adımda planlanabilir.
* **Broadcast Kayıtlarının Ayıklanması:** Tarama sırasında ağdaki gerçek cihazların yanında `ff-ff-ff-ff-ff-ff` ve `.255` gibi broadcast satırları da gelebilir; envanterin temiz kalması için bu kayıtlar filtrelenir.
* **Zaman Aşımı ve Paralellik:** Port taramada `connect_ex` ile kısa bir `timeout` değeri belirleyip `ThreadPoolExecutor` kullanmak, tek tek beklemeye kıyasla tarama süresini ciddi ölçüde kısaltır.
* **Modüler Ayrım:** Ağ keşfi, port tarama ve durum karşılaştırma mantığını ayrı modüllere bölmek hem hata ayıklamayı kolaylaştırır hem de kodu yeniden kullanılabilir kılar.

## Not

Bu araç yalnızca kendi ağınızda veya açıkça yetkili olduğunuz test ortamlarında kullanım içindir.

```

```
==================================================
ENGLISH SECTION / İNGİLİZCE BÖLÜM
==================================================

# NetPulse CLI (English)

A modular Python command-line tool that discovers devices on a local network, scans open TCP ports concurrently, and logs scan history in JSON format to report device and port changes.

## What It Does

* **Local Network & Subnet Detection (`netpulse/network_info.py`):** Identifies the local IPv4 address and `/24` subnet via the active network interface using the `ipaddress` module.
* **Device Discovery (`netpulse/discovery.py`):** Parses the system ARP table (`arp -a`) to extract IP and MAC addresses within the target subnet while filtering out broadcast entries (`ff-ff-ff-ff-ff-ff` and `.255`).
* **Concurrent TCP Port Scanning (`netpulse/port_scanner.py`):** Scans target TCP ports in parallel with timeout control using `socket` and `ThreadPoolExecutor`.
* **State Tracking & History Logging (`netpulse/tracker.py`):** Stores each scan with a timestamp and compares it against the previous scan to detect newly joined devices, offline devices, and port changes.
* **CLI Interface (`main.py`):** Provides options via `argparse` for custom port lists (`--ports`), continuous monitoring intervals (`--interval`), and history file paths (`--history`).

## Project Structure

```text
netpulse-cli/
├── netpulse/
│   ├── __init__.py
│   ├── network_info.py
│   ├── discovery.py
│   ├── port_scanner.py
│   └── tracker.py
├── main.py
├── history.json
├── requirements.txt
└── README.md
Usage
Single scan:

Bash
python main.py
Scan specific ports:

Bash
python main.py --ports 21,22,53,80,443,8080
Monitor at regular intervals (e.g., every 30 seconds):

Bash
python main.py --interval 30
Technical Notes & Takeaways
ARP Table vs. Active Discovery: arp -a only returns entries currently cached in the OS ARP table. Adding a lightweight ping/ARP sweep before scanning is a natural next step to catch quiet devices.

Filtering Broadcast Entries: ARP outputs can include broadcast rows such as ff-ff-ff-ff-ff-ff and .255; filtering them keeps the device inventory clean.

Timeouts & Concurrency: Using connect_ex with a short timeout alongside ThreadPoolExecutor significantly speeds up scans compared to sequential checks.

Modular Separation: Separating discovery, port scanning, and state comparison into distinct modules makes debugging and reuse much cleaner.

Disclaimer
Use this tool only on networks you own or have explicit permission to test.