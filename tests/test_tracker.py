import json
from pathlib import Path
from netpulse.tracker import compare_scans, record_scan, load_history

def test_compare_scans_no_changes():
    prev = [{"ip": "192.168.1.1", "mac": "aa", "open_ports": [80]}]
    curr = [{"ip": "192.168.1.1", "mac": "aa", "open_ports": [80]}]
    diff = compare_scans(prev, curr)
    
    assert len(diff["joined"]) == 0
    assert len(diff["left"]) == 0
    assert len(diff["port_changes"]) == 0

def test_compare_scans_detects_changes():
    prev = [{"ip": "192.168.1.1", "mac": "aa", "open_ports": [80]}]
    curr = [
        {"ip": "192.168.1.1", "mac": "aa", "open_ports": [80, 443]},
        {"ip": "192.168.1.2", "mac": "bb", "open_ports": []}
    ]
    diff = compare_scans(prev, curr)
    
    assert len(diff["joined"]) == 1
    assert diff["joined"][0]["ip"] == "192.168.1.2"
    assert len(diff["port_changes"]) == 1
    assert diff["port_changes"][0]["ip"] == "192.168.1.1"
    assert diff["port_changes"][0]["after"] == [80, 443]

def test_record_scan_creates_file(tmp_path: Path):
    # tmp_path, pytest'in geçici bir klasör oluşturmasını sağlar
    history_file = tmp_path / "test_history.json"
    curr_devices = [{"ip": "192.168.1.1", "mac": "aa", "open_ports": []}]
    
    record_scan(curr_devices, history_file=history_file)
    
    assert history_file.exists()
    history = load_history(history_file)
    assert len(history) == 1
    assert history[0]["device_count"] == 1