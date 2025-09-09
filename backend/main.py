import os
import google.generativeai as genai
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("API key not found. Please set GOOGLE_API_KEY in your .env file.")
genai.configure(api_key=api_key)

# Initialize FastAPI app
app = FastAPI()

# Configure CORS to allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins for simplicity
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

# Pydantic model for request body validation
class TextInput(BaseModel):
    text: str

# --- API Endpoint for Autocorrection ---
@app.post("/autocorrect")
async def autocorrect_text(input_data: TextInput):
    if not input_data.text.strip():
        return {"corrected_text": ""}
    
    # This prompt is crucial. It tells the AI its exact job.
    prompt = f"""
    You are a meticulous English editor. Your task is to correct the following text for any spelling, grammar, and punctuation errors.
    Do not alter the original meaning or tone of the text. Do not add any new content or your own opinions.
    Your response should ONLY be the corrected text and nothing else.

    Original Text: "{input_data.text}"
    
    Corrected Text:
    """

    try:
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content(prompt)
        # Clean up the response just in case the model adds extra formatting
        corrected_text = response.text.strip()
        return {"corrected_text": corrected_text}
    except Exception as e:
        print(f"Gemini API error: {e}")
        raise HTTPException(status_code=500, detail="Failed to get a response from the AI model.")

# --- Serve Frontend Files ---
app.mount("/static", StaticFiles(directory="frontend"), name="static")

@app.get("/")
async def read_index():
    return FileResponse('frontend/index.html')