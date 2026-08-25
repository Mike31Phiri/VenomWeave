import re
from typing import List, Dict, Any

class PipelineAnalyzer:
    def __init__(self):
        # Basic rule-based patterns
        self.rules = [
            {
                "id": "UNTRUSTED_SCRIPT_EXECUTION",
                "severity": "CRITICAL",
                "category": "Execution",
                "title": "Remote Script Execution",
                "pattern": r"(curl|wget)\s+.*?\|\s*(bash|sh)",
                "description": "Pipeline downloads and executes a script directly from a remote source.",
                "recommendation": "Download the script, verify its checksum, and then execute it."
            },
            {
                "id": "OBFUSCATED_COMMAND",
                "severity": "HIGH",
                "category": "Evasion",
                "title": "Base64 Encoded Command",
                "pattern": r"echo\s+.*?[a-zA-Z0-9+/=]{10,}.*?\|\s*base64\s+-(d|decode)\s*\|\s*(bash|sh)",
                "description": "Base64 encoded string decoded and executed, which is a common evasion technique.",
                "recommendation": "Avoid executing base64 encoded strings. Use cleartext commands."
            },
            {
                "id": "UNPINNED_ACTION",
                "severity": "MEDIUM",
                "category": "Dependency",
                "title": "Unpinned GitHub Action",
                "pattern": r"uses:\s+[a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+@v\d+(?!\.)\b",
                "description": "Using a major version tag for a GitHub Action can lead to execution of unexpected code if the tag is moved.",
                "recommendation": "Pin actions to a specific commit SHA."
            }
        ]

    def analyze(self, content: str) -> List[Dict[str, Any]]:
        findings = []
        lines = content.split('\n')
        
        for rule in self.rules:
            for i, line in enumerate(lines):
                if re.search(rule["pattern"], line):
                    findings.append({
                        "id": rule["id"],
                        "severity": rule["severity"],
                        "category": rule["category"],
                        "title": rule["title"],
                        "description": rule["description"],
                        "evidence": line.strip(),
                        "line_number": i + 1,
                        "recommendation": rule["recommendation"],
                        "confidence": "HIGH"
                    })
                    
        return findings
