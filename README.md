# AI Gmail Recruitment Agent

An AI-powered recruitment agent that automatically reads job applications from Gmail, parses resumes, dynamically extracts recruiter-defined fields using LLMs, and writes structured candidate data to Google Sheets.

## Why this project
Recruiters receive applications in unstructured formats and require different screening criteria for different roles. This agent adapts dynamically without code changes.

## Agent Behavior
- Reads incoming application emails
- Understands resumes using LLM reasoning
- Dynamically adapts to recruiter-defined schemas
- Outputs clean, structured data for decision-making

## Key Feature: Dynamic Field Extraction
Recruiters define required fields at runtime using `schemas/dynamic_fields.json`.  
No hardcoded extraction logic is used.

## Tech Stack
- Python
- OpenAI (LLMs)
- Gmail API
- Google Sheets API

## How to Run
1. Add credentials in `credentials/`
2. Set environment variables
3. Define fields in `schemas/dynamic_fields.json`
4. Run:
```bash
python app/main.py
