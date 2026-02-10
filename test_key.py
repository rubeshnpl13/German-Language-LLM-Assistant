import os
from langchain_google_genai import ChatGoogleGenerativeAI

# 1. SETUP API KEY
os.environ["GOOGLE_API_KEY"] = 'GOOGLE_API_KEY'

# 2. INITIALIZE MODEL (Using the stable 'gemini-pro')
llm = ChatGoogleGenerativeAI(model="gemini-pro") 

print("🤖 Connecting to Google AI...")

try:
    # 3. TEST
    response = llm.invoke("Say 'Hello, I am functioning!' in German.")
    print("✅ SUCCESS! The AI replied:\n" + response.content)
except Exception as e:
    print("❌ ERROR:", e)