import os
from langchain_google_genai import ChatGoogleGenerativeAI

# PASTE YOUR KEY BELOW
os.environ["GOOGLE_API_KEY"] = 'AIzaSyA9dAlHK-tNybO0CnyHwqiCGgJuSpgsj8M'

llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash")

try:
    response = llm.invoke("Say 'Hello, I am ready!' in German.")
    print("✅ SUCCESS! The AI replied:", response.content)
except Exception as e:
    print("❌ ERROR:", e)