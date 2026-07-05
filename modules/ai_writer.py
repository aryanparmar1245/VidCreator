from ollama import chat


def load_prompt(filename):
    with open(f"prompts/{filename}", "r", encoding="utf-8") as file:
        return file.read()


def generate_reel(prompt_file):
    prompt = load_prompt(prompt_file)

    response = chat(
        model="gemma3:1b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.message.content