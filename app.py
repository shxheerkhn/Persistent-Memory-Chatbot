import os
import streamlit as st
from dotenv import load_dotenv

import memory_handler
import llm_connector

load_dotenv()

st.set_page_config(
    page_title="Persistent Memory Chatbot",
    layout="wide",
)


@st.cache_resource
def get_memory_engine():
    return memory_handler.init_memory()


@st.cache_resource
def get_groq_client():
    return llm_connector.init_client()


st.title("Persistent Memory Chatbot")

try:
    memory = get_memory_engine()
    client = get_groq_client()
except Exception as e:
    st.error(f"Initialization Error: {e}")
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("Memory Management")
    st.write("Stored User Memories:")

    memories = memory_handler.get_all_memories(memory)
    if memories:
        for m in memories:
            st.markdown(f"- {m['memory']}")
    else:
        st.info("No memories stored yet.")

    st.divider()
    if st.button("Clear All Memories", use_container_width=True):
        memory_handler.clear_all_memories(memory)
        st.session_state.messages = []
        st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "memory_note" in message and message["memory_note"]:
            st.caption(message["memory_note"])

user_input = st.chat_input("Type your message here...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    relevant_mems = memory_handler.get_relevant_memories(memory, user_input)
    memory_context = memory_handler.format_memory_context(relevant_mems)

    history_for_llm = st.session_state.messages[:-1]

    response_text = llm_connector.get_response(
        client, user_input, memory_context, history_for_llm
    )

    turn_messages = [
        {"role": "user", "content": user_input},
        {"role": "assistant", "content": response_text},
    ]
    changes = memory_handler.store_memories(memory, turn_messages)
    change_descriptions = memory_handler.describe_memory_changes(changes)

    memory_note = ""
    if change_descriptions:
        memory_note = "Memory Updated: " + " | ".join(change_descriptions)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response_text,
            "memory_note": memory_note,
        }
    )
    st.rerun()
