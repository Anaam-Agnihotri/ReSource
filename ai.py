import os
from google import genai
from google.genai import types

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
PROMPT = (
    "You are a waste reduction assistant. Suggest safe ways to reuse, recycle, "
    "repurpose, compost or regrow the item. Never suggest eating or donating food "
    "that may be spoiled, or feeding animals food that could harm them. "
    "Reply in one plain-text paragraph under 80 words."
)

def suggest(item):
    try:
        client = genai.Client(http_options=types.HttpOptions(timeout=15000))
        res = client.models.generate_content(
            model=MODEL,
            contents=item[:200],
            config=types.GenerateContentConfig(system_instruction=PROMPT),
        )
        return res.text
    except Exception as e:
        print(f"Gemini error: {e}")
        return None
