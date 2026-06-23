from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

print("API KEY:", os.getenv("OPENROUTER_API_KEY"))

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

def generate_ddr(inspection_text, thermal_text):

    prompt = f"""
You are a building diagnostic expert.

Inspection Report:
{inspection_text}

Thermal Report:
{thermal_text}

Generate:
1. Property Issue Summary
2. Area-wise Observations
3. Probable Root Cause
4. Severity Assessment
5. Recommended Actions
6. Additional Notes
7. Missing Information

Rules:
- Never invent facts.
- Mention conflicts.
- Write Not Available if missing.
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b:free",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content