import os
from openai import OpenAI
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OpenAI API key not found!")

# Connect to OpenAI
client = OpenAI(api_key=api_key)

# Send a test message
response = client.responses.create(
    model="gpt-4.1-mini",
    input="You are an Instagram marketing expert. Give me one tip to improve influencer engagement."
)

print("\nSR NEXT AI Assistant:")
print(response.output_text)