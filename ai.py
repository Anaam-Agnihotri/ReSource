import os
from groq import Groq

MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")
PROMPT = (
    "You are a waste reduction assistant. Suggest safe ways to reuse, recycle, "
    "repurpose, compost or regrow the item. Never suggest eating or donating food "
    "that may be spoiled, or feeding animals food that could harm them. "
    "Reply in one plain-text paragraph under 80 words."
)

def suggest(item):
    try:
        res = Groq(timeout=15, max_retries=1).chat.completions.create(
            model=MODEL,
            messages=[{"role": "system", "content": PROMPT},
                      {"role": "user", "content": item[:200]}],
            reasoning_effort="low",
            max_completion_tokens=800,
        )
        return res.choices[0].message.content
    except Exception as e:
        print(f"Groq error: {e}")
        return None
