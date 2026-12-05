
import ollama

print("\nSR NEXT AI Assistant")
print("---------------------")

try:
    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": "You are an Instagram marketing expert. Give me one practical tip to improve influencer engagement."
            }
        ]
    )

    print("\nAI Marketing Tip:")
    print(response["message"]["content"])

except Exception as e:
    print("\nOllama Error:", e)
    print("Please check that Ollama is running and llama3.2 is available.")
