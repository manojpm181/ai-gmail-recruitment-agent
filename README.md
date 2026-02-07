# 🤖 AI Gmail Recruitment Agent

An end-to-end AI agent that automatically reads job application emails, extracts structured candidate information using LLMs, and writes the results into Google Sheets — built to demonstrate real-world AI product engineering.

> **Use case**: Automating resume screening and candidate data ingestion for hiring teams.

---

## 🚀 What This Project Does

This AI agent performs the following pipeline:

1. 📧 Reads job application emails from Gmail  
2. 📄 Parses attached resumes (PDF / TXT)  
3. 🧠 Uses an LLM to extract **dynamic fields** (defined at runtime)  
4. 📊 Writes clean, structured candidate data into Google Sheets  
5. 🌐 Exposes a FastAPI endpoint to trigger the agent  
6. 🖥️ Provides a React frontend to run the agent with one click  

---

## 🧠 Why This Matters

Hiring workflows are messy:
- Unstructured resumes
- Different application formats
- Manual data entry into ATS or Sheets

This project shows how **AI agents + APIs + data systems** can be combined to turn raw emails into usable structured data — exactly the kind of work expected from modern AI product interns.

---

## 🏗️ Architecture Overview

    Frontend (React)
        ↓ HTTP
    FastAPI Backend
        ↓
    Gmail Reader (API / Mock)
        ↓
    Resume Parser (PDF / TXT)
        ↓
    LLM Field Extractor (Dynamic schema)
        ↓
    Google Sheets Writer


---

## 📁 Project Structure

    ai-gmail-recruitment-agent/
    │
    ├── app/ 
    │ ├── api.py 
    │ ├── main.py 
    │ ├── gmail_reader.py 
    │ ├── resume_parser.py 
    │ ├── field_extractor.py 
    │ └── sheets_writer.py
    │
    ├── frontend/ # React frontend
    │
    ├── schemas/
    │ └── dynamic_fields.json 
    │
    ├── data/
    │ └── sample_resume.txt 
    │
    ├── credentials/
    │ ├── README.md
    │ ├── gmail_credentials.example.json
    │ └── sheets_credentials.example.json
    │
    ├── sample_outputs/
    │ └── output_example.json
    │
    ├── .env.example
    ├── requirements.txt
    └── README.md


---

## 🧩 Dynamic Field Extraction (Key Feature)

The agent does **not hardcode fields**.

Instead, fields are defined at runtime via:

    
    {
      "fields": ["Name", "Email", "Skills", "Experience", "Education"]
    }
The LLM extracts exactly these fields — making the agent flexible for:
- Different job roles
- Different hiring requirements
- Different downstream systems
---
## Credentials & Security

Real credentials are intentionally NOT committed.

This repository follows industry best practices:

- .env is ignored
- Google service account keys are ignored
- Example credential files are provided for setup

---
## ⚙️ Environment Setup
1️⃣ Clone the repository

    git clone https://github.com/<your-username>/ai-gmail-recruitment-agent.git
    cd ai-gmail-recruitment-agent

2️⃣ Backend setup (Python)

    python -m venv venv
    source venv/bin/activate   # Windows: venv\Scripts\activate
    pip install -r requirements.txt

Create .env:
    
    OPENAI_API_KEY=sk-xxxxxxxx
    SPREADSHEET_ID=your_google_sheet_id

3️⃣ Google Sheets setup
- Create a Google Sheet
- Share it with the Sheets service account email
- Grant Editor permission

▶️ Running the Backend

    uvicorn app.api:app --reload

Backend will run at:

    http://127.0.0.1:8000

▶️ Running the Frontend

    cd frontend
    npm install
    npm start


Frontend runs at:
    
    http://localhost:3000

##  Demo Mode (Important)

- Gmail API access via service accounts is restricted For demo/interview purposes:

    - Gmail ingestion falls back to mock data
    - LLM extraction falls back to mock values if quota is exceeded
    - This behavior is intentional and clearly handled in code.

📡 API Endpoint

    Run the agent
    POST /run-agent


Response:

    {
      "status": "success",
      "message": "Agent executed successfully. Check Google Sheet."
    }

##  Tech Stack

    Backend: Python, FastAPI
    
    Frontend: React
    
    LLM: OpenAI (with mock fallback)
    
    APIs: Gmail API, Google Sheets API
    
    Auth: Google Service Accounts
    
    Parsing: PyPDF

Deployment-ready design

## Sample Output

Structured rows written to Google Sheets:

    {
      "Name": "John Doe",
      "Email": "john@example.com",
      "Skills": "Python, ML, NLP",
      "Experience": "2 years",
      "Education": "B.Tech"
    }
---
## 👤 Author

Manoj P M
AI / ML Developer
📍 India

