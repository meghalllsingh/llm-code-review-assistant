# LLM Powered Code Review Assistant

## Overview

LLM Powered Code Review Assistant is an AI-based tool that analyzes source code and provides:

* Code Metrics
* Quality Scoring
* Security Analysis
* AI-Powered Code Reviews
* Downloadable Review Reports

The project combines static code analysis with Large Language Models to help developers improve code quality.

## Features

### Code Upload

* Upload Python, Java, JavaScript, and C++ files.

### Language Detection

* Automatically detects the programming language.

### Code Metrics

* Lines of Code
* Functions
* Classes
* Imports

### Quality Assessment

* Quality Score
* Complexity Level

### Security Scanning

* Detects security issues using Bandit.

### AI Review

* Bugs
* Performance Improvements
* Security Concerns
* Readability Improvements
* Refactored Code Suggestions

### Report Export

* Download complete code review reports.

## Tech Stack

* Python
* Streamlit
* Groq API
* Bandit
* AST (Abstract Syntax Tree)

## Project Architecture

User Code
→ Language Detection
→ Static Analysis
→ Security Scan
→ Quality Scoring
→ AI Review
→ Report Generation

## Installation

```bash
git clone <repository-url>
cd llm-code-review-assistant

python -m venv venv
source venv/Scripts/activate

pip install -r requirements.txt

streamlit run app.py
```

## Future Improvements

* Multi-file project analysis
* GitHub repository integration
* PDF report generation
* Advanced complexity metrics
* Team collaboration features
