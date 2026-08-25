import json
import re
from typing import List, Dict, Any

class DependencyAnalyzer:
    def __init__(self):
        self.suspicious_packages = ["malicious-pkg", "typosquatted-pkg"]
        self.typosquatting_patterns = [r"r[e3]qu[e3]st[s5]", r"l[o0]d[a4]sh"]

    def analyze_package_json(self, content: str) -> List[Dict[str, Any]]:
        findings = []
        try:
            data = json.loads(content)
            deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
            
            for pkg, version in deps.items():
                if pkg in self.suspicious_packages:
                    findings.append({
                        "severity": "CRITICAL",
                        "category": "Dependency",
                        "title": "Known Malicious Package",
                        "description": f"The package '{pkg}' is known to be malicious.",
                        "evidence": f'"{pkg}": "{version}"',
                        "recommendation": "Remove this package immediately.",
                        "confidence": "HIGH"
                    })
                
                # Check scripts for malicious commands
                scripts = data.get("scripts", {})
                for script_name, cmd in scripts.items():
                    if "postinstall" in script_name and re.search(r"(curl|wget)\s+.*", cmd):
                        findings.append({
                            "severity": "HIGH",
                            "category": "Execution",
                            "title": "Suspicious Post-install Script",
                            "description": "Post-install script downloads external resources.",
                            "evidence": f'"{script_name}": "{cmd}"',
                            "recommendation": "Review the install script to ensure it does not download malicious payloads.",
                            "confidence": "MEDIUM"
                        })
        except json.JSONDecodeError:
            pass # Or handle bad JSON
            
        return findings

    def analyze(self, filename: str, content: str) -> List[Dict[str, Any]]:
        if filename in ["package.json"]:
            return self.analyze_package_json(content)
        return []
