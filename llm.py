
import os
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv()

# Initialize Groq client
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=api_key)

# Generate response using LLM
def generate_response(prompt):

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
        max_completion_tokens=500
    )

    return response.choices[0].message.content



def generate_answer(question, context):

    prompt = f"""
    You are a helpful AI assistant.

    Answer the user's question using ONLY the
    information provided in the context below.

    If the answer is not available in the context,
    say that you don't know based on the document.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    return generate_response(prompt)
