from typing import Dict, List


def build_report(results: List[Dict[str, object]]) -> Dict[str, object]:
    if not results:
        return {
            "total_users": 0,
            "weak": 0,
            "medium": 0,
            "strong": 0,
            "average_entropy": 0,
            "recommendations": ["Run an audit to populate the report"],
        }

    weak = sum(1 for item in results if item["strength"] == "Weak")
    medium = sum(1 for item in results if item["strength"] == "Medium")
    strong = sum(1 for item in results if item["strength"] == "Strong")
    average_entropy = round(sum(int(item["entropy"]) for item in results) / len(results), 1)

    recommendations = []
    if weak:
        recommendations.append("Increase password length for weak accounts")
    if medium:
        recommendations.append("Require stronger complexity for medium accounts")
    recommendations.append("Enable MFA for privileged accounts")
    recommendations.append("Prevent reuse of common passwords")

    return {
        "total_users": len(results),
        "weak": weak,
        "medium": medium,
        "strong": strong,
        "average_entropy": average_entropy,
        "recommendations": recommendations,
    }
