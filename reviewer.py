import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

with open("sample_code/test.py", "r") as f:
    code = f.read()

#print(code)

with open("prompts/prompts.txt", "r") as f:
    prompt = f.read()

final_prompt = prompt.format(code = code)

#print(api_key)

client = Groq(api_key = api_key)

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages = [
        {
            "role": "user",
            "content": final_prompt
        }
    ]
)

print(response.choices[0].message.content)