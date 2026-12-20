import re


def analyze_code(code: str) -> list[dict]:

    findings = []

    rules = [
        {
            "pattern": r"\beval\s*\(",
            "title": "Dangerous eval usage",
            "severity": "high",
            "category": "security",
            "message": "Dynamic evaluation can execute untrusted input.",
            "recommendation": "Avoid eval(). Use safer parsing or explicit logic."
        },
        {
            "pattern": r"\bexec\s*\(",
            "title": "Dangerous exec usage",
            "severity": "high",
            "category": "security",
            "message": "Dynamic code execution can introduce security risks.",
            "recommendation": "Replace dynamic execution with explicit functions."
        },
        {
            "pattern": r"(?i)(api[_-]?key|secret|password|token)\s*=\s*['\"][^'\"]{8,}['\"]",
            "title": "Possible hardcoded secret",
            "severity": "high",
            "category": "secrets",
            "message": "A possible credential is hardcoded in source code.",
            "recommendation": "Move credentials into environment variables."
        },
        {
            "pattern": r"subprocess\..*shell\s*=\s*True",
            "title": "Subprocess shell execution",
            "severity": "medium",
            "category": "security",
            "message": "Shell execution can be dangerous with untrusted input.",
            "recommendation": "Prefer argument lists and avoid shell=True."
        }
    ]

    for line_number, line in enumerate(code.splitlines(), start=1):

        for rule in rules:

            if re.search(rule["pattern"], line):

                findings.append({
                    "title": rule["title"],
                    "severity": rule["severity"],
                    "category": rule["category"],
                    "line": line_number,
                    "message": rule["message"],
                    "recommendation": rule["recommendation"]
                })

    return findings