import os
from mem0 import Memory, MemoryClient

USER_ID = "default_user"

MEMORY_CONFIG = {
    "llm": {
        "provider": "groq",
        "config": {
            "model": "openai/gpt-oss-120b",
            "temperature": 0.1,
            "max_tokens": 1000,
        }
    },
    "embedder": {
        "provider": "huggingface",
        "config": {
            "model": "sentence-transformers/all-MiniLM-L6-v2",
        }
    },
    "vector_store": {
        "provider": "qdrant",
        "config": {
            "collection_name": "persistent_memory_chatbot",
            "path": "./mem0_data",
            "embedding_model_dims": 384,
            "on_disk": True,
        }
    }
}


def init_memory():
    api_key = os.getenv("MEM0_API_KEY") or os.getenv("mem0_API_KEY")
    if api_key and api_key.strip() and api_key.strip() != "mem0_api_key_here":
        return MemoryClient(api_key=api_key.strip())
    return Memory.from_config(MEMORY_CONFIG)


def get_relevant_memories(memory, query):
    if isinstance(memory, MemoryClient):
        results = memory.search(query=query, filters={"user_id": USER_ID})
    else:
        results = memory.search(query=query, user_id=USER_ID, limit=10)

    if isinstance(results, list):
        return results
    return results.get("results", [])


def store_memories(memory, messages):
    result = memory.add(messages, user_id=USER_ID)
    if isinstance(result, list):
        return result
    return result.get("results", [])


def format_memory_context(memories):
    if not memories:
        return "No memories stored yet."
    lines = ["Known facts about the user:"]
    for mem in memories:
        if isinstance(mem, dict) and "memory" in mem:
            lines.append(f"- {mem['memory']}")
    return "\n".join(lines)


def get_all_memories(memory):
    if isinstance(memory, MemoryClient):
        results = memory.get_all(filters={"user_id": USER_ID})
    else:
        results = memory.get_all(user_id=USER_ID)

    if isinstance(results, list):
        return results
    return results.get("results", [])


def clear_all_memories(memory):
    memory.delete_all(user_id=USER_ID)


def describe_memory_changes(changes):
    if not isinstance(changes, list):
        return []
    descriptions = []
    for change in changes:
        if not isinstance(change, dict):
            continue
        event = change.get("event", "")
        mem_text = change.get("memory", "")
        if event == "ADD":
            descriptions.append(f"Remembered: {mem_text}")
        elif event == "UPDATE":
            prev = change.get("previous_memory", "")
            descriptions.append(f"Updated: '{prev}' -> '{mem_text}'")
        elif event == "DELETE":
            descriptions.append(f"Forgot: {mem_text}")
    return descriptions
