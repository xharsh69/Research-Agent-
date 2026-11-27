# Research Agent

A Python research assistant built with LangChain and LangGraph. It uses Groq for the language model and Tavily for web search.

## Features

- Structured research prompts
- Live web search through Tavily
- Groq-hosted LLM integration
- Configurable environment variables

## Project Structure

```text
REASRCH_AGENT/
|-- app.py
|-- agent/
|   `-- agent1.py
|-- Models/
|   `-- models.py
|-- Prompt/
|   `-- prompt1.py
|-- Tools/
|   `-- tools.py
|-- requirements.txt
|-- .env.example
`-- .gitignore
```

## Setup

### 1. Create and activate a virtual environment

```powershell
py -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
```

### 2. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Configure environment variables

Copy `.env.example` to `.env`, then add your keys:

```powershell
Copy-Item .env.example .env
```

Required keys:

- `GROQ_API_KEY`: Groq API key
- `TAVILY_API_KEY`: Tavily API key

Never commit `.env` or API keys.

## Run

```powershell
python app.py
```

The current entry point runs a research query for "latest Agentic AI frameworks" and prints the final response.

## Before GitHub Upload

The repository `.gitignore` excludes virtual environments, Python caches, local environment files, build output, IDE settings, logs, and temporary files.
