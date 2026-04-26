"""Quick standalone test to verify your Gemini API key works."""
import google.generativeai as genai

API_KEY = "AIzaSyB9yiQNrJAOOmCnszciubF15FZng9jfQBE"

print(f"Testing key: {API_KEY[:10]}...{API_KEY[-4:]}")
print()

genai.configure(api_key=API_KEY)

# Test 1: List models
print("--- Test 1: Listing available models ---")
try:
    models = genai.list_models()
    for m in models:
        if 'generateContent' in m.supported_generation_methods:
            print(f"  OK: {m.name}")
    print("Models listed successfully!")
except Exception as e:
    print(f"  FAILED: {e}")

print()

# Test 2: Simple text generation
print("--- Test 2: Simple text generation ---")
try:
    model = genai.GenerativeModel('gemini-2.0-flash-lite')
    response = model.generate_content("Say hello in one word.")
    print(f"  OK - Gemini says: {response.text}")
except Exception as e:
    print(f"  FAILED: {e}")
