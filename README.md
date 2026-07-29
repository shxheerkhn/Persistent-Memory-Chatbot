# Persistent Memory Chatbot

A personalized, stateful AI chatbot built with Streamlit, Groq (`openai/gpt-oss-120b`), and Mem0. The chatbot remembers user preferences, personal details, and factual statements across sessions, updates outdated facts dynamically, and provides complete memory management through a clean sidebar dashboard.

---

## Features

- **Persistent Memory Layer**: Automatically extracts, indexes, and stores facts about the user across application restarts.
- **Dynamic Context Injection**: Semantically retrieves relevant memories for every user message and injects them into the LLM system prompt context.
- **Explicit Memory Update Notifications**: Detects memory additions, updates, and deletions in real-time and displays explicit notification captions under bot responses.
- **Dual-Mode Mem0 Support**:
  - **Mem0 Cloud**: Connects to the hosted Mem0 platform using `MEM0_API_KEY`.
  - **Local Self-Hosted**: Operates offline using local HuggingFace embeddings (`sentence-transformers`) and a file-based Qdrant vector database (`./mem0_data`).
- **Sidebar Memory Dashboard**: Displays all currently stored memories with a one-click option to clear memory.
- **Zero Emojis UI**: Minimalist, clean dashboard interface.

---

## Tech Stack

| Layer | Technology |
|:---|:---|
| **Frontend UI** | Streamlit |
| **LLM Engine** | Groq API (`openai/gpt-oss-120b`) |
| **Memory Framework** | Mem0 (`mem0ai`) |
| **Local Embeddings** | HuggingFace (`sentence-transformers/all-MiniLM-L6-v2`) |
| **Local Vector DB** | Qdrant Local (`qdrant-client`) |
| **Configuration** | `python-dotenv` |

---

## Architecture Flow

```
[User Message]
      │
      ▼
[Memory Retrieval (Mem0)] ───► [Query Vector Store / Cloud]
      │
      ▼
[Format Memory Context]
      │
      ▼
[Prompt Generation] ───► [Groq API (openai/gpt-oss-120b)]
      │
      ▼
[Bot Response Displayed]
      │
      ▼
[Memory Extraction (Mem0)] ───► [Update Vector Store / Cloud]
      │
      ▼
[Display Update Notification]
```

---

## Project Structure

```
Persistent Memory Chatbot/
├── app.py              # Main Streamlit application
├── llm_connector.py    # Groq LLM integration
├── memory_handler.py   # Dual-mode Mem0 memory engine
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variable template
├── .env                # Private API key configuration
├── README.md           # Documentation
└── mem0_data/          # Auto-created local Qdrant vector store directory
```

---

## Installation & Setup

### 1. Clone & Navigate to Repository

```bash
cd "c:/Spiral Labs Work/Persistent Memory Chatbot"
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file based on `.env.example`:

```env
GROQ_API_KEY=your_groq_api_key_here
mem0_API_KEY=your_mem0_api_key_here
```

*Note: If `mem0_API_KEY` is omitted, the application automatically runs in local self-hosted mode with file-based Qdrant vector storage.*

---

## Usage

Start the Streamlit application:

```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501`.

---

## Testing & Verification

1. **Fact Storage**: Send a statement like `"I live in Lahore and enjoy football"`. Verify it appears in the sidebar memory panel.
2. **Fact Recall**: In a new session, ask `"What sport should I play?"`. The bot will recall and suggest football.
3. **Fact Overriding**: Say `"I moved to Karachi recently"`. The bot will update the memory and display an update caption: `Memory Updated: Updated: 'User lives in Lahore' -> 'User moved to Karachi'`.
4. **Memory Clearance**: Click **Clear All Memories** in the sidebar to reset all stored facts.

---

Build by Shaheer Khan
For Spiral Labs
