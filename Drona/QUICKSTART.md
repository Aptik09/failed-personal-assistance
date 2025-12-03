# Drona — Quick Start Guide

Your fully functional personal AI assistant is ready to use. Here's how to get started in 30 seconds.

## Step 1: Start the Chat
```powershell
cd d:\Drona
python chat.py
```

The first time, it will ask you to paste your API key (already saved in config.json).

## Step 2: Start Chatting!

Type any question or command:

```
You: Hello Drona, what can you do?
You: add task Learn about AI
You: tasks
You: motivate
You: remind Study 2025-11-26 14:00
You: reminders
You: search python
You: quit
```

## Key Features You Have Now

### 💬 Chat with Jarvis-like AI
- Ask questions about your documents
- Get conversational responses powered by Mistral LLM
- RAG (Retrieval-Augmented Generation) — Drona reads your docs to answer accurately

### 📝 Task Management
- `add task <name>` — add a task
- `tasks` — see all tasks
- Tasks are stored locally in your database

### 🔍 Search Documents
- `search <query>` — search all your ingested documents
- Uses both keyword search (FTS) and semantic search (embeddings)

### 💪 Motivation
- `motivate` — get your daily quote + personalized advice

### ⏰ Reminders
- `remind <title> YYYY-MM-DD HH:MM` — set a reminder
- `reminders` — see all your reminders

### 📄 Add Your Documents
Before chatting, ingest your documents so Drona can read them:

```powershell
# Add a local file
python ingest.py --file "C:\path\to\my_notes.txt"

# Or add a webpage
python ingest.py --url "https://example.com/article"

# Then rebuild embeddings
python embeddings.py --build
```

## Files You Created

```
D:\Drona\
├── chat.py              ← Main interactive chat
├── ingest.py            ← Add documents/URLs
├── embeddings.py        ← Build search index
├── reminders.py         ← Manage reminders
├── drona.db             ← Tasks database
├── knowledge.db         ← Documents database
├── reminders.db         ← Reminders database
├── config.json          ← API key (saved)
├── chat_memory.json     ← Chat history
└── embeddings/          ← Search indexes (FAISS)
```

## Next Steps

1. **Add your documents** to make Drona smarter about your personal data
2. **Test reminders** with real use cases
3. **When ready**: Switch to 100% offline with a local LLM (instructions coming)

## Troubleshooting

| Problem | Solution |
|---------|----------|
| "API key not set" | API key is saved in `config.json` — already done! |
| "No documents found" | Run `python ingest.py --file <path>` to add docs |
| Slow responses | Normal on first request (model loading); subsequent are faster |
| Chat generation errors | Verify internet connection for OpenRouter API |

## Commands Reference

```bash
# Chat
python chat.py

# Ingest
python ingest.py --file <path>
python ingest.py --url <url>

# Search
python retrieve.py "<query>"

# Reminders
python reminders.py --add "<title>" 2025-11-26 14:30
python reminders.py --list
python reminders.py --check

# Embeddings
python embeddings.py --build
python embeddings.py --clear

# Tests
python demo_chat.py
python test_integration.py
```

## Tips

- **Personalize Drona**: Add your notes, PDFs, bookmarks, and guides — Drona learns from them
- **Set reminders**: Use for recurring tasks ("remind Review 2025-11-26 10:00")
- **Search while chatting**: Type `search <query>` inside chat to find docs
- **Persistent memory**: Chat history is saved — Drona remembers your conversation

## Enjoy!

You now have a fully functional offline-capable personal AI assistant. Start chatting! 🚀

---

**Want to go fully offline later?**  
When you're ready, we can switch to a local LLM (Llama 2 or similar) so Drona runs 100% locally with no external API calls. Just let me know!
