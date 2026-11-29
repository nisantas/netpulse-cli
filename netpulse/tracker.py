from datetime import datetime, timezone
import json
from pathlib import Path


def load_history(history_path: Path) -> list[dict]:
    """Önceki tarama kayıtlarını JSON dosyasından okur."""
    if not history_path.exists():
        return []
    with history_path.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_history(history_path: Path, records: list[dict]) -> None:
    """Güncel tarama geçmişini JSON dosyasına yazar."""
    with history_path.open("w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)


def compare_scans(previous_devices: list[dict], current_devices: list[dict]) -> dict:
    """Önceki ve şu anki cihaz durumlarını karşılaştırıp değişiklikleri çıkarır."""
    prev_map = {d["ip"]: d for d in previous_devices}
    curr_map = {d["ip"]: d for d in current_devices}

    joined = [curr_map[ip] for ip in curr_map if ip not in prev_map]
    left = [prev_map[ip] for ip in prev_map if ip not in curr_map]

    port_changes = []
    for ip in curr_map:
        if ip in prev_map:
            prev_ports = prev_map[ip].get("open_ports", [])
            curr_ports = curr_map[ip].get("open_ports", [])
            if prev_ports != curr_ports:
                port_changes.append({
                    "ip": ip,
                    "before": prev_ports,
                    "after": curr_ports,
                })

    return {
        "joined": joined,
        "left": left,
        "port_changes": port_changes,
    }


def record_scan(current_devices: list[dict], history_file: str = "history.json") -> dict:
    """Yeni taramayı kaydeder ve önceki taramayla fark raporunu döndürür."""
    path = Path(history_file)
    history = load_history(path)

    previous_devices = history[-1]["devices"] if history else []
    diff = compare_scans(previous_devices, current_devices)

    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "device_count": len(current_devices),
        "devices": current_devices,
        "changes": diff,
    }
    history.append(entry)
    save_history(path, history)
    return diff


if __name__ == "__main__":
    sample_scan = [
        {"ip": "192.168.1.1", "mac": "e4-fb-5d-48-18-99", "open_ports": [53, 80, 443]},
        {"ip": "192.168.1.38", "mac": "aa-bb-cc-dd-ee-01", "open_ports": []},
    ]
    changes = record_scan(sample_scan, "test_history.json")
    print("Değişiklik özeti:", changes)