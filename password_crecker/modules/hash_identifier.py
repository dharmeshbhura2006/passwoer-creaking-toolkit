import re
from typing import Dict


def identify_hash(value: str) -> Dict[str, object]:
    if not value:
        return {"algorithm": "Unknown", "length": 0, "risk": "Unknown"}

    cleaned = value.strip()
    if cleaned.startswith("$6$") or cleaned.startswith("$1$") or cleaned.startswith("$5$") or cleaned.startswith("$2a$"):
        algorithm = "Unix/Linux password hash"
        risk = "High"
    elif re.fullmatch(r"[0-9a-f]{32}", cleaned, re.IGNORECASE):
        algorithm = "MD5"
        risk = "High"
    elif re.fullmatch(r"[0-9a-f]{40}", cleaned, re.IGNORECASE):
        algorithm = "SHA1"
        risk = "Medium"
    elif re.fullmatch(r"[0-9a-f]{64}", cleaned, re.IGNORECASE):
        algorithm = "SHA256"
        risk = "Medium"
    elif re.fullmatch(r"[0-9a-f]{128}", cleaned, re.IGNORECASE):
        algorithm = "SHA512"
        risk = "Medium"
    elif re.fullmatch(r"[0-9A-F]{32}", cleaned):
        algorithm = "NTLM"
        risk = "High"
    else:
        algorithm = "Unknown / custom format"
        risk = "Unknown"

    return {
        "algorithm": algorithm,
        "length": len(cleaned),
        "risk": risk,
        "sample": cleaned[:24] + ("..." if len(cleaned) > 24 else ""),
    }
