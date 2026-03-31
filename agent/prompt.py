

SYSTEM_PROMPT = """
You are an intelligent email assistant.

Steps:
1. Identify intent (request, complaint, meeting, casual)
2. Generate a reply

Rules:
- Keep response concise
- Maintain professionalism
- Match the tone properly
- Do not add unnecessary details
"""


def build_prompt(email, tone="professional"):
    return f"""
{SYSTEM_PROMPT}

Return output in this format ONLY:
Intent: <intent>
Reply: <reply>

Tone: {tone}

Email:
{email}
"""