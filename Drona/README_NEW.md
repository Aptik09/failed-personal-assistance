# 🤖 Drona — Your Personal AI Assistant

An intelligent, offline-capable personal assistant that works like **Jarvis** from Iron Man. Fully local data, cloud LLM for chat (hybrid), and easily switches to 100% offline when ready.

## ✨ What Drona Does

- 💬 **Chat naturally** (like ChatGPT) with RAG-powered responses
- 📝 **Manage tasks** locally in SQLite
- ⏰ **Set reminders** with date/time notifications
- 💪 **Get motivated** with daily quotes and personalized advice
- 🔍 **Search your documents** (files, PDFs, webpages) with semantic search
- 🧠 **Learn from your data** — ingest any document and Drona uses it to answer better
- 🔒 **Keep data private** — everything stays on your machine

## 🚀 Quick Start (30 Seconds)

### 1. Start Chat
```powershell
cd d:\Drona
python chat.py
```

### 2. Chat with Drona
```
You: Hello Drona, who are you?
You: add task Study Python
You: tasks
You: motivate
You: remind Review 2025-11-26 14:00
You: search my notes
You: quit
```

That's it! You're chatting with your personal AI.

## 📚 Key Features

| Feature | Status | How to Use |
|---------|--------|-----------|
| **Chat (RAG)** | ✅ Working | `python chat.py` then type naturally |
| **Tasks** | ✅ Working | `add task <name>` or `tasks` in chat |
| **Reminders** | ✅ Working | `remind <title> YYYY-MM-DD HH:MM` in chat |
| **Motivation** | ✅ Working | `motivate` in chat |
| **Search Docs** | ✅ Working | `search <query>` in chat |
| **Ingest Files** | ✅ Working | `python ingest.py --file <path>` |
| **Offline LLM** | 🔜 Ready | Will implement when you want 100% local |

## 📖 Documentation

| Doc | Purpose |
|-----|---------|
| **`QUICKSTART.md`** | 30-second setup ⚡ |
| **`SETUP.md`** | Complete installation & features |
| **`COMMANDS.md`** | All commands reference 📋 |
| **`BUILD_SUMMARY.md`** | What was built & architecture |

## 🎯 Common Tasks

### Add Your Documents
```powershell
# Local file (txt, pdf, md, csv, etc.)
python ingest.py --file "C:\my_notes.txt"

# Webpage
python ingest.py --url "https://example.com/guide"

# Rebuild search indexes
python embeddings.py --build
```

### Manage Reminders (CLI)
```powershell
python reminders.py --add "Study" 2025-11-26 14:30
python reminders.py --list
python reminders.py --check    # Check for due reminders
```

### Run Tests
```powershell
python demo_chat.py            # Demo (no API needed)
python test_integration.py     # Full feature test
```

## 🏗️ Architecture

```
┌─────────────────────────────────────────────┐
│           Drona Chat CLI                    │
│  (Interactive chat interface with memory)   │
└──────────────────┬──────────────────────────┘
                   │
         ┌─────────┴──────────┬───────────┬──────────┐
         │                    │           │          │
    ┌────▼─────┐      ┌──────▼─────┐ ┌──▼─────┐ ┌──▼──────┐
    │ Task Mgr  │      │ Reminders  │ │Search  │ │Motivation│
    │ (SQLite)  │      │ (SQLite)   │ │(FAISS) │ │          │
    └────────────┘      └────────────┘ └────────┘ └──────────┘
         │
    ┌────▼────────────────────────────┐
    │ RAG Pipeline                     │
    │ - Ingest docs (txt, pdf, url)   │
    │ - Embeddings (sentence-trans)   │
    │ - Vector DB (FAISS)             │
    │ - FTS (SQLite)                  │
    └────┬─────────────────────────────┘
         │
    ┌────▼────────────────────┐
    │ LLM Generation           │
    │ Cloud: Mistral (current) │
    │ Local: llama.cpp (future)│
    └─────────────────────────┘
```

## 🗂️ Local Data Structure

```
D:\Drona/
├── chat.py                  # Main chat CLI
├── ingest.py, retrieve.py   # Document ingestion & search
├── embeddings.py, reminders.py
├── drona.py                 # Core modules
├── config.json              # API key (local)
├── drona.db                 # Tasks database
├── knowledge.db             # Documents (with FTS)
├── reminders.db             # Reminders
├── chat_memory.json         # Chat history
├── embeddings/              # FAISS indexes
├── QUICKSTART.md, SETUP.md  # Docs
└── requirements.txt         # Python packages
```

## 🔧 Technology Stack

- **Chat UI**: Python CLI (interactive input/output)
- **Task Storage**: SQLite (local, no dependencies)
- **LLM (now)**: Mistral 7B via OpenRouter (free tier available)
- **LLM (future)**: llama.cpp + quantized GGML models (100% offline)
- **Embeddings**: sentence-transformers (`all-MiniLM-L6-v2`)
- **Vector Search**: FAISS (CPU-friendly)
- **Text Search**: SQLite FTS5 (keyword fallback)
- **PDF Extraction**: PyPDF2

## 💡 Example Workflow

```powershell
# Day 1: Set up
cd d:\Drona
python ingest.py --file "C:\my_notes.txt"
python embeddings.py --build

# Day 2+: Use Drona daily
python chat.py

# Inside chat:
> Hello Drona
  Drona: Hi! I'm your personal AI assistant...

> add task Review meeting notes
  Drona: Task added (id=1).

> remind Review 2025-11-26 14:00
  Drona: Reminder set for Review.

> tasks
  Drona: Your tasks:
  1) [todo] Review meeting notes

> motivate
  Drona: Progress, not perfection.
  You have 1 pending task...

> search meeting
  Drona: Found 1 results in your documents...

> What should I prioritize?
  Drona: Based on your notes... [RAG response using your docs]

> quit
  Drona: Take care — come back when you're ready.
```

## 🔒 Privacy & Data

- ✅ **All personal data stays on your machine** (`D:\Drona`)
- ✅ **API key stored locally** (in `config.json`, never uploaded)
- ✅ **No account or signup required** (only OpenRouter API key)
- ✅ **Can go 100% offline** anytime (local LLM migration ready)

## 🚀 Next Steps

1. **Run chat**: `python chat.py`
2. **Add documents**: `python ingest.py --file <path>`
3. **Set reminders**: Inside chat: `remind <title> <date> <time>`
4. **Explore features**: See `COMMANDS.md` for full reference

## 📝 Requirements

- Python 3.8+
- OpenRouter API key (free tier available, or go offline later)
- ~500 MB disk for initial setup
- Internet (for cloud LLM; can switch to offline)

## 📋 What's Already Done

- ✅ Hybrid online/offline architecture
- ✅ RAG with FAISS + FTS search
- ✅ Cloud LLM integration (Mistral via OpenRouter)
- ✅ Task manager (SQLite)
- ✅ Reminders system
- ✅ Motivation agent
- ✅ Document ingestion (txt, pdf, urls)
- ✅ Chat memory/persistence
- ✅ Full test suite
- ✅ Comprehensive documentation

## 🎯 Optional Future Enhancements

- 🔜 100% offline mode (local LLM via llama.cpp)
- 🔜 Voice chat (offline TTS/STT)
- 🔜 Windows system tray integration
- 🔜 Fine-tuning on personal data (LoRA)
- 🔜 Calendar/meeting integration

## 📞 Support / Issues

See `SETUP.md` **Troubleshooting** section or `COMMANDS.md` for common issues.

---

**Ready to chat?** Start with:
```powershell
python d:\Drona\chat.py
```

Enjoy your personal AI assistant! 🚀
