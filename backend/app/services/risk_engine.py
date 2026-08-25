from typing import List
from app.models.finding import Finding

class RiskEngine:
    def __init__(self):
        self.severity_weights = {
            "CRITICAL": 10,
            "HIGH": 7,
            "MEDIUM": 4,
            "LOW": 1
        }

    def calculate_score(self, findings: List[Finding]) -> int:
        score = 0
        for f in findings:
            score += self.severity_weights.get(f.severity.upper(), 0)
        return min(score, 100) # Cap at 100 for example

    def determine_level(self, score: int) -> str:
        if score >= 50:
            return "CRITICAL"
        elif score >= 20:
            return "HIGH"
        elif score >= 10:
            return "MEDIUM"
        elif score > 0:
            return "LOW"
        return "SAFE"
