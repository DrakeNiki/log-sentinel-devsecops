import re
from datetime import datetime, timezone
from app.schemas import LogEntry

SUSPICIOUS_PATTERNS = [
    re.compile(r"(?i)failed password"),
    re.compile(r"(?i)sql injection|union select|or 1=1"),
    re.compile(r"(?i)unauthorized|forbidden|403|401"),
    re.compile(r"(?i)brute\s?force"),
    re.compile(r"(?i)root access|privilege escalation"),
]

anomalies_store: list[dict] = []

def analyze_log(entry: LogEntry) -> dict:
    reasons: list[str] = []

    if entry.level.upper() in {"ERROR", "CRITICAL"}:
        reasons.append(f"High severity level: {entry.level.upper()}")

    for pattern in SUSPICIOUS_PATTERNS:
        if pattern.search(entry.message):
            reasons.append(f"Matched pattern: {pattern.pattern}")

    is_anomaly = len(reasons) > 0
    result = {
        "is_anomaly": is_anomaly,
        "reasons": reasons,
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "log_entry": entry.model_dump(),
    }

    if is_anomaly:
        anomalies_store.append(result)

    return result