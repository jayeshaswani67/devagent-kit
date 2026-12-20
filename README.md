# 🚀 DevAgent Kit – AI Code Review Toolkit

A developer-focused code review toolkit built with **Python, FastAPI, and LangGraph**. Analyze source code, identify selected risky patterns, and receive structured code review findings through a simple web dashboard and REST API.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688)
![LangGraph](https://img.shields.io/badge/LangGraph-Workflow-orange)
![License](https://img.shields.io/badge/Status-Prototype-yellow)

---

## 📌 Overview

DevAgent Kit is an early-stage AI developer toolkit designed to demonstrate an extensible code review workflow.

It combines a rule-based analysis engine, a LangGraph workflow, a FastAPI backend, and a lightweight browser-based frontend.

The current version focuses on detecting selected risky code patterns and returning actionable recommendations.

## ✨ Features

- **Code Analysis:** Analyze submitted source code.
- **Security Pattern Detection:** Identify selected risky patterns such as dynamic execution and possible hardcoded credentials.
- **Structured Findings:** Return findings with severity, category, line number, and recommendations.
- **REST API:** Integrate code review into other developer tools.
- **LangGraph Workflow:** Organize analysis through a graph-based workflow.
- **Web Dashboard:** Submit code and view review results in a browser.
- **FastAPI Documentation:** Explore and test API endpoints through Swagger UI.

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python |
| API Framework | FastAPI |
| Agent Workflow | LangGraph |
| Data Validation | Pydantic |
| Frontend | HTML, Tailwind CSS, JavaScript |
| API Testing | Swagger UI, Pytest |

## 📂 Project Structure

```text
devagent-kit/
│
├── backend/
│   ├── app/
│   │   ├── agents/
│   │   │   ├── state.py
│   │   │   ├── graph.py
│   │   │   └── nodes.py
│   │   │
│   │   ├── api/
│   │   │   └── routes/
│   │   │       └── review.py
│   │   │
│   │   ├── schemas/
│   │   │   └── review.py
│   │   │
│   │   ├── services/
│   │   │   └── rule_engine.py
│   │   │
│   │   └── main.py
│   │
│   ├── tests/
│   ├── examples/
│   ├── docs/
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   └── index.html
│
├── README.md
├── LICENSE
└── .gitignore
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or newer
- Git
- Visual Studio Code (recommended)
- VS Code Live Server extension (for the frontend)

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/devagent-kit.git
```

```bash
cd devagent-kit
```

### 2. Navigate to the backend

```bash
cd backend
```

### 3. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Start the backend server

```bash
python -m uvicorn app.main:app --reload --port 8000
```

The backend will run at:

`http://127.0.0.1:8000`

### 6. Open API documentation

Visit:

`http://127.0.0.1:8000/docs`

Health check:

`http://127.0.0.1:8000/health`

### 7. Start the frontend

Open the project in VS Code.

Navigate to:

```text
frontend/index.html
```

Right-click and select **Open with Live Server**.

The frontend expects the backend at:

```text
http://127.0.0.1:8000
```

Make sure the backend is running before testing code reviews.

## 🔌 API Reference

### Health Check

**GET** `/health`

Example response:

```json
{
  "status": "healthy"
}
```

### Code Review

**POST** `/api/v1/review/`

Example request:

```json
{
  "code": "password = 'mysecretpassword123'\\nprint(password)",
  "language": "python"
}
```

Example response:

```json
{
  "total_findings": 1,
  "findings": [
    {
      "title": "Possible hardcoded secret",
      "severity": "high",
      "category": "secrets",
      "line": 1,
      "message": "A possible credential is hardcoded in source code.",
      "recommendation": "Move credentials into environment variables."
    }
  ]
}
```

For the complete interactive API documentation, use Swagger UI at `/docs`.

## 🧪 Running Tests

From the `backend` directory:

```bash
python -m pytest
```

## 🔍 Current Analysis Capabilities

The current rule engine checks selected patterns, including:

- `eval()` usage
- `exec()` usage
- Possible hardcoded credentials
- Certain subprocess shell-execution patterns

These checks are basic pattern-based heuristics, not comprehensive security analysis.

## 🗺️ Roadmap

- [x] FastAPI backend
- [x] Initial rule-based analysis engine
- [x] LangGraph workflow integration
- [x] Basic web dashboard
- [ ] Expanded security rules
- [ ] Improved language-specific analysis
- [ ] LLM-powered code review
- [ ] Repository-level scanning
- [ ] Automated code-fix suggestions
- [ ] CI/CD integration

## ⚠️ Limitations and Disclaimer

DevAgent Kit is an early-stage prototype and educational developer toolkit.

- It does not perform comprehensive security auditing.
- Detection is based on a limited set of code patterns.
- False positives and false negatives are possible.
- The language field is currently accepted by the API but does not enable full language-specific analysis.
- LLM-powered review is not currently implemented.
- Do not rely on this toolkit as the sole security control for production applications.

Always conduct independent code reviews and security testing.

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Make your changes.
4. Test your implementation.
5. Submit a pull request.

## 📄 License

See the [LICENSE](LICENSE) file for the applicable usage terms.

## 👨‍💻 Project

**DevAgent Kit**  
Part of the AgentForge developer tools initiative.

Built for developers exploring practical code review automation and AI agent workflows.