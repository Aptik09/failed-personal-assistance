# Drona Commands & Reference Card

Print this out or keep it handy while using Drona!

## 🎯 Quick Start (30 seconds)

```powershell
cd d:\Drona
python chat.py          # Start chatting!
```

## 💬 Chat Commands (inside `python chat.py`)

### Information
| Command | Example | Purpose |
|---------|---------|---------|
| Chat | `What do you know?` | Ask Drona anything |
| `tasks` | `tasks` | See all your tasks |
| `motivate` | `motivate` | Get daily motivation |
| `reminders` | `reminders` | See all reminders |

### Task Management
| Command | Example | Purpose |
|---------|---------|---------|
| `add task` | `add task Study Python` | Create a task |
| `tasks` | `tasks` | List all tasks |

### Reminders
| Command | Example | Purpose |
|---------|---------|---------|
| `remind` | `remind Study 2025-11-26 14:30` | Set a reminder |
| `reminders` | `reminders` | List all reminders |

### Knowledge
| Command | Example | Purpose |
|---------|---------|---------|
| `search` | `search Python basics` | Search your documents |

### Exit
| Command | Example | Purpose |
|---------|---------|---------|
| `quit` | `quit` | Exit chat |

## 🔧 Command-Line Tools (PowerShell)

### Ingest Documents
```powershell
# Add a local file (txt, pdf, md, etc.)
python ingest.py --file "C:\Users\Your\Documents\notes.txt"

# Add a webpage
python ingest.py --url "https://example.com/article"
```

### Search
```powershell
# Simple keyword search
python retrieve.py "search term"
```

### Build Embeddings (for semantic search)
```powershell
# Build FAISS index for faster, smarter search
python embeddings.py --build

# Clear embeddings if needed
python embeddings.py --clear
```

### Manage Reminders (command line)
```powershell
# Add reminder
python reminders.py --add "Review code" 2025-11-26 14:30

# List pending reminders
python reminders.py --list

# List all reminders (including completed)
python reminders.py --list-all

# Check for due reminders
python reminders.py --check

# Mark as completed
python reminders.py --complete 1
```

### Testing
```powershell
# Demo without API key (local features only)
python demo_chat.py

# Test with LLM (requires API key)
python test_chat_with_llm.py

# Full integration test
python test_integration.py

# Basic smoke tests
python smoke_test.py
```

## 📁 Important Files & Folders

| File | Purpose |
|------|---------|
| `chat.py` | Main interactive chat |
| `config.json` | Stores your API key (local, safe) |
| `drona.db` | Tasks database |
| `knowledge.db` | Documents database |
| `reminders.db` | Reminders database |
| `chat_memory.json` | Chat history (current session) |
| `embeddings/` | FAISS search indexes |

## 🗺️ Common Workflows

### Workflow 1: Set Up Documents
```powershell
# 1. Ingest a file
python ingest.py --file "C:\my_notes.txt"

# 2. Build search indexes
python embeddings.py --build

# 3. Start chat and search
python chat.py
# Inside chat: search my notes
```

### Workflow 2: Task & Reminder
```powershell
# Start chat
python chat.py

# Inside chat:
# add task Review Python docs
# remind Review 2025-11-26 14:00
# reminders
```

### Workflow 3: Daily Use
```powershell
python chat.py

# Inside chat:
# tasks              (see what needs doing)
# motivate           (get inspired)
# Search documents   (search <query>)
# Chat naturally     (ask questions)
# remind Study 2025-11-26 20:00
# quit
```

## ⚙️ Setup (Already Done!)

- ✅ Python packages installed (`sentence-transformers`, `faiss-cpu`, `PyPDF2`, etc.)
- ✅ API key saved in `config.json`
- ✅ Databases initialized
- ✅ FAISS indexes built

## 🆘 Troubleshooting

| Issue | Solution |
|-------|----------|
| "Module not found" | Run `python -m pip install -r requirements.txt` |
| "API key not set" | Key is already in `config.json` — should work! |
| "No documents found" | Ingest files first: `python ingest.py --file <path>` |
| Slow first chat | Normal — model loading. Subsequent chats are faster. |
| Can't find document | Use `search <term>` inside chat or try `python retrieve.py "<term>"` |

## 💡 Tips & Tricks

1. **Personalize Drona**: Add your notes, PDFs, articles → Drona learns from them
2. **Use search first**: Search documents before asking, then chat for synthesis
3. **Set reminders**: Use for recurring tasks and deadlines
4. **Check motivation daily**: Great for staying productive
5. **Persistent memory**: Chat history is saved between sessions

## 📊 Data Storage

All data stored locally in `D:\Drona/`:
- Tasks: `drona.db`
- Documents: `knowledge.db`
- Reminders: `reminders.db`
- Config: `config.json`
- Chat history: `chat_memory.json`

**None of this leaves your computer** (except API calls to OpenRouter for LLM).

## 🚀 Next Steps

1. **Start using**: `python chat.py`
2. **Add documents**: `python ingest.py --file <path>`
3. **Set reminders**: Inside chat: `remind <title> <date> <time>`
4. **Go offline**: When ready, we can switch to local LLM (no external API calls)

---

**Enjoy your personal AI assistant Drona!** 🎯

For detailed docs, see `SETUP.md` or `QUICKSTART.md`.
