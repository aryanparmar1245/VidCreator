from ollama import chat

prompt = """
You are a professional Instagram content creator.

Create ONE viral Instagram reel.

Niche:
Finance and Luxury Lifestyle

Output ONLY in this format:

TITLE:
...

HOOK:
...

BODY:
...

CTA:
...

Keep it under 40 words.

The hook must make people stop scrolling.
"""

response = chat(
    model="gemma3:1b",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

print(response.message.content)