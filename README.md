# Agentic Git PR Creator (Git Feature Implementation Agent)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
This project simulates an autonomous AI developer's workflow. When given a feature request, the agent writes the Python code, automatically isolates the work in a temporary local git repository, creates a feature branch, commits the code, and generates a professional Pull Request description using an LLM.

## Features
- **Code Generation:** Autonomously writes script code based on user prompt.
- **Git Automation:** Uses Python's `subprocess` to execute safe local git operations (`init`, `checkout -b`, `add`, `commit`).
- **PR Drafts:** Automatically generates a comprehensive Pull Request markdown summary based on the diff.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.
3. Ensure `git` is installed and available in your system's PATH.

## Usage
Run the agent, passing in a feature request:
```bash
python src/pr_agent.py --feature "Create a Python script that generates a random password of length 16"
```
