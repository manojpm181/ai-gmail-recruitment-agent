from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.main import run_agent


app = FastAPI(title="AI Gmail Recruitment Agent")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/run-agent")
def run_ai_agent():
    run_agent()
    return {
        "status": "success",
        "message": "Agent executed successfully. Check Google Sheet."
    }
