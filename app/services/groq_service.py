import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def analyze_document(scrubbed_text: str):
    """
    Sends the scrubbed document to Groq and returns an analysis.
    """

    prompt = f"""
You are a financial analyst.

Analyze the following financial records and provide:

1. Summary
2. Spending categories
3. Important observations
4. Potential unusual transactions

Financial Records:

{scrubbed_text}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content