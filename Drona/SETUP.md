# Drona — Your Personal AI Assistant (Online Hybrid)

An offline-first personal assistant that works like Jarvis/ChatGPT. Fully local data + cloud LLM for chat.

**Status**: ✅ Fully working. Chat with Drona now with RAG, tasks, motivation, and reminders.

## Features

- **Local Knowledge Base**: Ingest your documents, notes, and PDFs into a local SQLite DB with FTS.
- **Semantic Search**: Embeddings-based retrieval (FAISS) for relevant document context.
- **RAG Chat**: Chat interface with Retrieval-Augmented Generation (retrieves your docs, then generates responses).
- **Task Manager**: Add, list, delete tasks. Tasks stored locally in SQLite.
- **Reminders & Scheduler**: Set reminders with date/time, check for due alerts.
- **Motivation Agent**: Daily quotes and personalized advice based on pending tasks.
- **Memory**: Persistent chat history within sessions (stored locally).
- **Fully Offline Option**: Can switch to 100% offline when ready (local LLM via llama.cpp).

## Quick Start

### 1. Install Dependencies
```powershell
cd d:\Drona
python -m pip install -r requirements.txt
```

### 2. Ingest Your Documents

Add files (txt, md, pdf, etc.) or URLs:
```powershell
# Ingest a local file
python ingest.py --file "C:\path\to\my_notes.txt"

# Or ingest a webpage
python ingest.py --url "https://example.com/page"
```

### 3. Build Embeddings (for semantic search)
```powershell
python embeddings.py --build
```

### 4. Set Up API Key (Optional but needed for chat)

Get a free OpenRouter API key from https://openrouter.ai (takes 2 min).

Then set it:
```powershell
$env:OPENROUTER_API_KEY="sk-or-..."
```

Or paste it when prompted on first run.

### 5. Run Interactive Chat
```powershell
python chat.py
```

You can now:
- Chat with Drona naturally (uses your ingested documents for context)
- Type `tasks` to see tasks
- Type `add task <name>` to add tasks
- Type `motivate` for daily motivation
- Type `search <query>` to search documents
- Type `quit` to exit

## Commands

| Command | Description |
|---------|-------------|
| `chat.py` | Interactive chat with RAG + cloud LLM |
| `ingest.py --file <path>` | Ingest local files into knowledge DB |
| `ingest.py --url <url>` | Fetch and ingest a webpage |
| `retrieve.py "<query>"` | Simple keyword search (FTS) |
| `embeddings.py --build` | Build semantic search index |
| `reminders.py --add "<title>" YYYY-MM-DD HH:MM` | Add a reminder |
| `reminders.py --list` | List pending reminders |
| `reminders.py --check` | Check for due reminders |
| `demo_chat.py` | Demo without API key |
| `test_chat_with_llm.py` | Test full RAG + LLM |

## Chat Commands (inside `chat.py`)

| Command | Example |
|---------|---------|
| Chat naturally | "What do you know about X?" |
| `tasks` | Show all tasks |
| `add task <name>` | `add task Study Python` |
| `motivate` | Get daily motivation |
| `search <query>` | Search your documents |
| `remind <title> <date> <time>` | `remind Study 2025-11-26 14:30` |
| `reminders` | List pending reminders |
| `quit` | Exit chat |

## Local Data Structure

```
D:\Drona\
├── drona.py              # Main modules (TaskManager, KnowledgeBase, etc.)
├── chat.py               # Interactive chat CLI
├── ingest.py             # Document ingestion
├── embeddings.py         # Embedding & FAISS index builder
├── retrieve.py           # Simple retrieval
├── drona.db              # SQLite DB for tasks
├── knowledge.db          # SQLite DB for documents
├── embeddings/           # FAISS index + metadata
├── chat_memory.json      # Chat history (per session)
├── config.json           # Config (API key stored here)
└── requirements.txt      # Python dependencies
```

## Offline Transition

Once you verify everything works online, we can switch to **100% offline** by:
- Downloading a quantized local LLM (e.g., 7B Llama 2) via `llama.cpp`.
- Replacing the cloud API call in `chat.py` with a local inference wrapper.
- No external API calls, fully local.

See `OFFLINE_GUIDE.md` (coming soon) for instructions.

## Architecture

1. **Ingestion**: Files/URLs → SQLite `knowledge.db` (plain text + metadata).
2. **Retrieval**: 
   - Simple keyword search (FTS5 in `knowledge.db`).
   - Semantic search (embeddings + FAISS index).
3. **Generation**: Query + context → Cloud LLM (OpenRouter) → Response.
4. **Memory**: Chat history stored in `chat_memory.json` (local).
5. **Tasks/Actions**: Local SQLite tasks DB + scheduler (optional).

## Demo

Run a demo without API key:
```powershell
python demo_chat.py
```

This shows local features (tasks, motivation, search) in action.

## Troubleshooting

- **"API key not set"**: Run `$env:OPENROUTER_API_KEY='your-key'` before `python chat.py`.
- **"No documents found"**: Ingest documents first using `ingest.py`.
- **Slow embeddings**: First run downloads the model (~40 MB). Subsequent runs are cached.
- **Connection errors**: Check your internet connection and OpenRouter API status.

## Next Steps

- Add reminders/scheduler with Windows Task Scheduler integration.
- Prepare offline LLM migration (llama.cpp).
- Add voice interaction (optional, offline TTS/STT).
- Implement LoRA fine-tuning on your personal data (optional).

## License

MIT. Uses open-source models and libraries.
