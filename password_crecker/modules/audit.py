import csv
import io
from typing import List, Dict, Optional

from modules.strength_checker import analyze_password


def analyze_uploaded_csv(uploaded_file: Optional[object]) -> List[Dict[str, object]]:
    if uploaded_file is None:
        sample = "Username,Password\nadmin,admin123\njohn,Password123\nalice,A@1b9P#qw\n"
        stream = io.StringIO(sample)
    else:
        stream = io.StringIO(uploaded_file.read().decode("utf-8"))

    reader = csv.DictReader(stream)
    results: List[Dict[str, object]] = []
    for row in reader:
        username = row.get("Username") or row.get("username") or "unknown"
        password = row.get("Password") or row.get("password") or ""
        analysis = analyze_password(password)
        results.append(
            {
                "user": username,
                "password": password,
                "strength": analysis["rating"],
                "risk": "High" if analysis["rating"] == "Weak" else "Medium" if analysis["rating"] == "Medium" else "Low",
                "entropy": analysis["entropy"],
            }
        )
    return results
