import os
import httpx
from dotenv import load_dotenv
from linux_assistant_agent.schemas import ModelResponse
load_dotenv()

API_BASE_URL = os.getenv("API_BASE_URL")
API_KEY=os.getenv("API_KEY")

def generate_response(request : str) -> ModelResponse:
    if not API_BASE_URL or not API_KEY:
        raise RuntimeError("API_KEY or BASE url not setup")

    with httpx.Client(base_url=API_BASE_URL,timeout=30) as client:
        response = client.post("/generate",json={"request":request},headers={"X-API-KEY":API_KEY})
        response.raise_for_status()
    
    return ModelResponse.model_validate(response.json())