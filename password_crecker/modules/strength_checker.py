import math
import re
from typing import Dict, List

COMMON_PASSWORDS = {
    "password",
    "password123",
    "hello",
    "hello123",
    "qwerty",
    "admin",
    "admin123",
    "letmein",
    "welcome",
    "welcome123",
    "abc123",
    "iloveyou",
    "rahul123",
}


def analyze_password(password: str) -> Dict[str, object]:
    if not password:
        return {"length": 0, "score": 0, "rating": "Very Weak", "recommendations": ["Enter a password"]}

    length = len(password)
    has_upper = bool(re.search(r"[A-Z]", password))
    has_lower = bool(re.search(r"[a-z]", password))
    has_digit = bool(re.search(r"\d", password))
    has_symbol = bool(re.search(r"[^A-Za-z0-9]", password))
    has_repeated = bool(re.search(r"(.)\\1{2,}", password))
    has_keyboard_pattern = bool(re.search(r"(123|qwerty|asdf|zxcv)", password.lower()))
    is_common = password.lower() in COMMON_PASSWORDS or password.lower() in {p for p in COMMON_PASSWORDS if len(p) <= len(password)}

    entropy = int(round(length * math.log2(94)))
    score = length + (10 if has_upper else 0) + (10 if has_lower else 0) + (10 if has_digit else 0) + (12 if has_symbol else 0)
    if has_repeated:
        score -= 8
    if has_keyboard_pattern:
        score -= 10
    if is_common:
        score -= 12

    if score >= 48:
        rating = "Strong"
    elif score >= 30:
        rating = "Medium"
    else:
        rating = "Weak"

    recommendations = []
    if length < 12:
        recommendations.append("Increase length to at least 12 characters")
    if not has_upper:
        recommendations.append("Add uppercase letters")
    if not has_lower:
        recommendations.append("Add lowercase letters")
    if not has_digit:
        recommendations.append("Add numbers")
    if not has_symbol:
        recommendations.append("Add a symbol")
    if is_common:
        recommendations.append("Avoid common passwords")
    if has_keyboard_pattern:
        recommendations.append("Avoid keyboard patterns")

    return {
        "password": password,
        "length": length,
        "uppercase": has_upper,
        "lowercase": has_lower,
        "number": has_digit,
        "symbol": has_symbol,
        "repeated": has_repeated,
        "keyboard_pattern": has_keyboard_pattern,
        "common_password": is_common,
        "entropy": entropy,
        "score": score,
        "rating": rating,
        "recommendations": recommendations,
    }
