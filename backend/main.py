from fastapi import FastAPI, UploadFile, File, HTTPException
import os
import time

import google.generativeai as genai

# Use the free Google AI Studio API Key
API_KEY = os.environ.get("GEMINI_API_KEY", "your-free-api-key")

# Configure the SDK globally
if API_KEY != "your-free-api-key":
    genai.configure(api_key=API_KEY)

app = FastAPI(
    title="Digital Asset Lineage API", 
    description="Backend for the Google Solution Challenge Lineage Tracker.",
    version="1.0.4"
)

def analyze_with_gemini_free(image_bytes: bytes, mime_type: str) -> str:
    """Uses the free Google AI Studio API to analyze the asset."""
    model = genai.GenerativeModel('gemini-2.0-flash-lite')
    
    prompt = """
    Analyze this asset for digital lineage tracking.
    1. Describe the core contents of the image in detail.
    2. Identify any visible signs of digital manipulation, AI generation, or cropping.
    3. Generate a high-level semantic summary that can be used for vector similarity matching.
    Respond in a structured JSON format.
    """
    
    # Retry up to 3 times with wait if we hit rate limits
    for attempt in range(3):
        try:
            response = model.generate_content([
                {"mime_type": mime_type, "data": image_bytes},
                prompt
            ])
            return response.text
        except Exception as e:
            if "429" in str(e) and attempt < 2:
                print(f"Rate limited. Waiting 40s before retry {attempt + 2}/3...")
                time.sleep(40)
            else:
                raise e

@app.get("/")
def read_root():
    return {
        "status": "API is running!", 
        "mode": "Free AI Studio Mode (google-generativeai SDK)",
        "api_key_set": API_KEY != "your-free-api-key"
    }

@app.get("/api/v1/test-key")
def test_api_key():
    """Quick test: text-only request to check if the API key works."""
    try:
        model = genai.GenerativeModel('gemini-2.0-flash-lite')
        response = model.generate_content("Say hello in one word.")
        return {
            "status": "success",
            "api_key_works": True,
            "gemini_response": response.text
        }
    except Exception as e:
        return {
            "status": "failed",
            "api_key_works": False,
            "error": str(e)
        }

@app.get("/api/v1/list-models")
def list_available_models():
    """Lists all available Gemini models."""
    try:
        models = genai.list_models()
        model_names = [m.name for m in models if 'generateContent' in [x.name for x in m.supported_generation_methods]]
        return {"available_models": model_names}
    except Exception as e:
        return {"error": str(e)}

@app.post("/api/v1/fingerprint")
async def fingerprint_asset(file: UploadFile = File(...)):
    """Receive an uploaded asset and analyze it directly with Gemini."""
    if API_KEY == "your-free-api-key":
        return {
            "error": "API Key not set.",
            "message": "Please get a free key from aistudio.google.com and set GEMINI_API_KEY.",
            "received_filename": file.filename
        }

    try:
        contents = await file.read()
        analysis_result = analyze_with_gemini_free(contents, file.content_type)
        
        return {
            "status": "success",
            "filename": file.filename,
            "storage": "Local Memory (No GCS required)",
            "gemini_analysis": analysis_result
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
