import google.generativeai as genai
import os

# 1. Setup Key
os.environ["GOOGLE_API_KEY"] = 'AIzaSyA9dAlHK-tNybO0CnyHwqiCGgJuSpgsj8M'
genai.configure(api_key=os.environ["GOOGLE_API_KEY"])

print("🔍 Checking available models for your API key...")

try:
    # 2. List Models
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"  - {m.name}")
except Exception as e:
    print("❌ Error listing models:", e)