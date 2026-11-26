# 🤖 AI Coding Agent

**An AI-powered coding assistant that generates, validates, tests, and manages Python code using natural language instructions.**

## 📌 Project Overview

AI Coding Agent is an intelligent coding assistant developed using Python and FastAPI. It helps developers generate Python code from natural language prompts using Generative AI.

The system receives user instructions, generates code using an AI model, validates Python syntax, and allows users to test and manage generated code.

The main goal is to simplify software development by reducing manual coding effort with the help of AI agents.

## ✨ Key Features

- **AI Code Generation:** Generate Python code from natural language prompts.
- **Code Validation:** Check generated Python code for syntax errors.
- **Code Testing:** Test generated Python programs.
- **Error Handling:** Identify and handle code execution errors.
- **File Management:** Save and manage generated Python files.
- **FastAPI Backend:** Build and expose REST API endpoints.
- **Interactive Documentation:** Test API endpoints using Swagger UI.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API development |
| Generative AI / LLM | AI code generation |
| Pydantic | Data validation |
| Uvicorn | Application server |
| HTML, CSS, JavaScript | Frontend |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
AI_CODING_AGENT/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes.py
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── coder.py
│   │   ├── tester.py
│   │   └── graph.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── llm.py
│   │   └── code_utils.py
│   └── tools/
│       ├── __init__.py
│       └── file_tools.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── workspace/
│   └── generated_projects/
│       └── generated_code.py
│
├── tests/
│   ├── test_api.py
│   ├── test_coder.py
│   └── test_tester.py
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to Project Directory

```bash
cd AI_CODING_AGENT
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure Environment Variables

Create a `.env` file in the project root.

Add your AI provider API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Never upload your actual API key to GitHub.

### Step 7: Run the Application

```bash
uvicorn app.main:app --reload
```

### Step 8: Access the Application

Open your browser:

- API Server: http://127.0.0.1:8000
- Swagger Documentation: http://127.0.0.1:8000/docs

## 🔄 Application Workflow

1. User enters a natural language coding instruction.
2. FastAPI receives the user's request.
3. The AI Coding Agent processes the instruction.
4. The AI model generates Python code.
5. The generated code is checked for syntax errors.
6. The user can test the generated code.
7. Generated files are saved in the workspace.

## 🎯 Project Objectives

- Build an AI-powered coding assistant.
- Understand and implement AI agent workflows.
- Automate Python code generation.
- Validate and test AI-generated code.
- Integrate Generative AI with FastAPI.

## 🚀 Future Enhancements

- Support multiple programming languages.
- Implement automatic debugging and code correction.
- Integrate multiple LLM providers.
- Add advanced AI agent workflows using LangGraph.
- Build an interactive coding interface.
- Add secure code execution.
- Enable complete project generation.

## 👨‍💻 Author

**Shivarathri Amarnath**

Aspiring AI Developer

**Skills:** Python | FastAPI | Generative AI | AI Agents | Machine Learning

## 📄 License

This project is developed for educational and learning purposes.
