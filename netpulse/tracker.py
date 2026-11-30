from datetime import datetime, timezone
import json
from pathlib import Path


def load_history(history_path: Path) -> list[dict]:
    """Önceki tarama kayıtlarını JSON dosyasından okur."""
    if not history_path.exists():
        return []
    try:
        with history_path.open("r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError) as exc:
        print(f"[Uyarı] Geçmiş dosyası okunamadı: {exc}")
        return []


def save_history(history_path: Path, records: list[dict]) -> None:
    """Güncel tarama geçmişini JSON dosyasına yazar."""
    try:
        with history_path.open("w", encoding="utf-8") as f:
            json.dump(records, f, ensure_ascii=False, indent=2)
    except OSError as exc:
        print(f"[Hata] Geçmiş dosyası yazılamadı: {exc}")


def compare_scans(
    previous_devices: list[dict],
    current_devices: list[dict],
    key: str = "ip",
) -> dict:
    """Önceki ve şu anki cihaz durumlarını karşılaştırıp değişiklikleri çıkarır."""
    prev_map = {d[key]: d for d in previous_devices}
    curr_map = {d[key]: d for d in current_devices}

    joined = [curr_map[k] for k in curr_map if k not in prev_map]
    left = [prev_map[k] for k in prev_map if k not in curr_map]

    port_changes = []
    for k in curr_map:
        if k in prev_map:
            prev_ports = prev_map[k].get("open_ports", [])
            curr_ports = curr_map[k].get("open_ports", [])
            if prev_ports != curr_ports:
                port_changes.append({
                    key: k,
                    "before": prev_ports,
                    "after": curr_ports,
                })

    return {
        "joined": joined,
        "left": left,
        "port_changes": port_changes,
    }


def record_scan(
    current_devices: list[dict],
    history_file: str | Path = "history.json",
    max_entries: int = 100,
) -> dict:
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

    # Geçmiş çok büyürse eski kayıtları temizle
    if len(history) > max_entries:
        history = history[-max_entries:]

    save_history(path, history)
    return diff


if __name__ == "__main__":
    sample_scan = [
        {"ip": "192.168.1.1", "mac": "e4-fb-5d-48-18-99", "open_ports": [53, 80, 443]},
        {"ip": "192.168.1.38", "mac": "aa-bb-cc-dd-ee-01", "open_ports": []},
    ]
    changes = record_scan(sample_scan, "test_history.json")
    print("Değişiklik özeti:", changes)