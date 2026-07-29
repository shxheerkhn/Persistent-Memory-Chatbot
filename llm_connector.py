import os
from groq import Groq

MODEL_NAME = "openai/gpt-oss-120b"

SYSTEM_PROMPT_TEMPLATE = """You are a helpful assistant with persistent memory.
You remember facts about the user from previous conversations.

{memory_context}

Use these facts naturally in conversation. Do not mention that you are reading from a memory system. If the user shares new information that contradicts a remembered fact, acknowledge the update naturally.
Do not use emojis in your responses under any circumstances."""


def init_client():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY environment variable is missing.")
    return Groq(api_key=api_key)


def get_response(client, user_message, memory_context, chat_history):
    formatted_system_prompt = SYSTEM_PROMPT_TEMPLATE.format(
        memory_context=memory_context
    )

    messages = [{"role": "system", "content": formatted_system_prompt}]

    for msg in chat_history:
        messages.append({"role": msg["role"], "content": msg["content"]})

    messages.append({"role": "user", "content": user_message})

    completion = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        temperature=0.7,
        max_tokens=1000,
    )

    return completion.choices[0].message.content
