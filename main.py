from fastapi import FastAPI
from pydantic import BaseModel
import openai
import json
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

app = FastAPI()

class TicketRequest(BaseModel):
    ticket_text: str

@app.get("/")
def read_root():
    return {"message": "Welcome to the Ticket Classifier API"}

@app.post("/classify")
async def classify_ticket(request: TicketRequest):
    prompt = f"""
    Summarize the following support ticket and classify it:
    Ticket: {request.ticket_text}

    Respond in JSON:
    {{
        "summary": "...",
        "type": "bug" | "feature" | "billing"
    }}
    """

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )

    result = json.loads(response.choices[0].message['content'])
    return result
