# DRONA - DOCUMENTATION INDEX

Welcome to Drona! Here's a guide to all available documentation.

---

## 🚀 Getting Started (START HERE)

### For First-Time Users
**Read**: [`GUI_QUICKSTART.md`](GUI_QUICKSTART.md) (5 min read)
- How to launch Drona
- Basic navigation
- Quick examples
- Troubleshooting tips

### For Complete Overview
**Read**: [`COMPLETE_BUILD.md`](COMPLETE_BUILD.md) (15 min read)
- All 4 phases explained
- Feature checklist
- Architecture overview
- Technology stack

### What Was Built Today?
**Read**: [`TODAY_BUILD.md`](TODAY_BUILD.md) (10 min read)
- Today's build summary
- Phase 4 deliverables
- File inventory
- Quick launch commands

---

## 📖 Comprehensive Guides

### Web & Desktop GUI
**Read**: [`GUI_README.md`](GUI_README.md) (20 min read)
- Complete interface guide
- All features explained
- API endpoint documentation
- Multi-device setup
- Voice features
- Keyboard shortcuts
- Troubleshooting

### Installation & Setup
**Read**: [`SETUP.md`](SETUP.md) (10 min read)
- Python environment setup
- Dependency installation
- Database initialization
- Configuration
- API key setup

### Quick Start (All Modes)
**Read**: [`QUICKSTART.md`](QUICKSTART.md) (15 min read)
- CLI usage
- Chat examples
- Task management
- Reminder usage
- Search examples
- Ingestion walkthrough

### Command Reference
**Read**: [`COMMANDS.md`](COMMANDS.md) (5 min read)
- All CLI commands
- Command syntax
- Examples for each
- Output formats

### Build Details
**Read**: [`BUILD_SUMMARY.md`](BUILD_SUMMARY.md) (10 min read)
- Technical implementation
- Database schemas
- API documentation
- Code organization

### Getting Started
**Read**: [`START_HERE.md`](START_HERE.md) (5 min read)
- Entry point for new users
- Main features overview
- How to navigate docs
- Common workflows

---

## 🎯 Quick References

### I want to...

#### Chat with Drona
1. Read: [`GUI_QUICKSTART.md`](GUI_QUICKSTART.md) → Chat section
2. Run: `python app.py`
3. Open: http://localhost:5000

#### Add a Task
1. Read: [`GUI_README.md`](GUI_README.md) → Tasks section
2. Click: "✅ Tasks" in sidebar
3. Enter task and click "+ Add Task"

#### Set a Reminder
1. Read: [`GUI_README.md`](GUI_README.md) → Reminders section
2. Click: "🔔 Reminders" in sidebar
3. Pick date/time, click "+ Add Reminder"

#### Search My Documents
1. Read: [`QUICKSTART.md`](QUICKSTART.md) → Search section
2. Click: "🔍 Search" in sidebar
3. Type query, choose search type

#### Use Voice (Talk to Drona)
1. Read: [`GUI_README.md`](GUI_README.md) → Voice Features section
2. Drona speaks all responses automatically
3. Click 🎤 to speak questions instead of typing

#### Ingest Documents
1. Read: [`QUICKSTART.md`](QUICKSTART.md) → Ingestion section
2. Run: `python ingest.py --file myfile.txt`
3. Or: `python ingest.py --url https://example.com/article`

#### Access on Mobile/Tablet
1. Read: [`GUI_README.md`](GUI_README.md) → Multi-Device Access
2. Run Flask: `python app.py`
3. On phone: Open browser → http://<your-ip>:5000

#### Use Desktop App (Native Window)
1. Read: [`GUI_QUICKSTART.md`](GUI_QUICKSTART.md) → Desktop App section
2. Run: `python desktop_app.py`
3. Looks and feels like native app with system tray

#### Adjust Voice Settings
1. Read: [`GUI_README.md`](GUI_README.md) → Voice Features section
2. Click: ⚙️ Settings in sidebar
3. Adjust: Speed, Volume, Auto-speak toggle

#### Access Different Interfaces
1. Web: `python app.py` → http://localhost:5000
2. Desktop: `python desktop_app.py`
3. CLI: `python drona.py`
4. Mobile: Same Flask server, different device

---

## 📚 Documentation by Topic

### User Guides
- [`GUI_QUICKSTART.md`](GUI_QUICKSTART.md) - Quick launcher guide
- [`GUI_README.md`](GUI_README.md) - Complete GUI manual
- [`QUICKSTART.md`](QUICKSTART.md) - All features quickstart

### Technical Guides
- [`SETUP.md`](SETUP.md) - Installation & configuration
- [`BUILD_SUMMARY.md`](BUILD_SUMMARY.md) - Technical details
- [`COMMANDS.md`](COMMANDS.md) - Command reference

### Overview Documents
- [`COMPLETE_BUILD.md`](COMPLETE_BUILD.md) - Full system overview
- [`TODAY_BUILD.md`](TODAY_BUILD.md) - Today's deliverables
- [`START_HERE.md`](START_HERE.md) - Entry point

---

## 🔧 Configuration Files

### Main Config
**File**: `config.json`
- API key storage
- LLM model selection
- Voice settings
- Other preferences

**Example**:
```json
{
  "api_key": "sk-or-v1-...",
  "llm_model": "mistral-7b",
  "voice_speed": 150
}
```

### Requirements
**File**: `requirements.txt`
- All Python dependencies
- Versions specified
- Install with: `pip install -r requirements.txt`

---

## 📁 File Organization

### Core Modules
- `drona.py` - Original CLI with core classes
- `chat.py` - Chat with RAG + LLM
- `voice.py` - Text-to-speech and speech-to-text

### Knowledge Base
- `ingest.py` - Import documents
- `retrieve.py` - Search documents (FTS)
- `embeddings.py` - Semantic search (FAISS)

### Web Interface
- `app.py` - Flask REST API server
- `templates/index.html` - Web UI
- `static/style.css` - Styling
- `static/script.js` - Frontend logic

### Desktop App
- `desktop_app.py` - PyQt5 wrapper

### Data Storage
- `drona.db` - Tasks database
- `knowledge.db` - Documents database
- `reminders.db` - Reminders database
- `chat_memory.json` - Chat history
- `embeddings/` - Vector search index

### Launcher
- `launch_drona.bat` - One-click launcher (Windows)

---

## 🎬 Launch Methods

### Method 1: Batch Launcher (Easiest)
```bash
double-click launch_drona.bat
```
Choose option from menu

### Method 2: Web Browser
```bash
python app.py
# Then: http://localhost:5000
```

### Method 3: Desktop App
```bash
python desktop_app.py
```

### Method 4: CLI
```bash
python drona.py
```

### Method 5: Mobile/Tablet
1. Run: `python app.py`
2. On phone: http://<your-ip>:5000

---

## 🆘 Help & Support

### Common Questions

**Q: How do I start Drona?**
A: See [`GUI_QUICKSTART.md`](GUI_QUICKSTART.md) or run `launch_drona.bat`

**Q: How do I use voice?**
A: See [`GUI_README.md`](GUI_README.md) → Voice Features section

**Q: Can I use on mobile?**
A: Yes! See [`GUI_README.md`](GUI_README.md) → Multi-Device Access

**Q: How do I add my documents?**
A: See [`QUICKSTART.md`](QUICKSTART.md) → Ingestion section

**Q: Can I use offline?**
A: Yes, preparing for llama.cpp. See [`COMPLETE_BUILD.md`](COMPLETE_BUILD.md) → Offline Mode

**Q: Is my data private?**
A: Yes! All stored locally. See [`GUI_README.md`](GUI_README.md) → Security & Privacy

**Q: Why is it slow?**
A: Check [`GUI_README.md`](GUI_README.md) → Performance Tips

### Troubleshooting

**Voice not working?**
- See: [`GUI_README.md`](GUI_README.md) → Troubleshooting

**Port 5000 in use?**
- See: [`GUI_README.md`](GUI_README.md) → Troubleshooting

**Can't connect on mobile?**
- See: [`GUI_README.md`](GUI_README.md) → Troubleshooting

**API key issues?**
- See: [`SETUP.md`](SETUP.md) → Configuration

---

## 📊 Documentation Stats

| Document | Size | Read Time |
|----------|------|-----------|
| GUI_QUICKSTART.md | 3 KB | 5 min |
| GUI_README.md | 25 KB | 20 min |
| COMPLETE_BUILD.md | 18 KB | 15 min |
| TODAY_BUILD.md | 15 KB | 10 min |
| SETUP.md | 8 KB | 10 min |
| QUICKSTART.md | 12 KB | 15 min |
| BUILD_SUMMARY.md | 10 KB | 10 min |
| COMMANDS.md | 5 KB | 5 min |
| START_HERE.md | 4 KB | 5 min |
| **TOTAL** | **100 KB** | **95 min** |

---

## 🎓 Learning Path

### Beginner (15 minutes)
1. Read: [`GUI_QUICKSTART.md`](GUI_QUICKSTART.md)
2. Read: [`TODAY_BUILD.md`](TODAY_BUILD.md)
3. Launch Drona and try it!

### Intermediate (45 minutes)
1. Read: [`COMPLETE_BUILD.md`](COMPLETE_BUILD.md)
2. Read: [`GUI_README.md`](GUI_README.md)
3. Try all features (chat, tasks, reminders, search, voice)

### Advanced (2 hours)
1. Read: [`SETUP.md`](SETUP.md)
2. Read: [`BUILD_SUMMARY.md`](BUILD_SUMMARY.md)
3. Read: [`COMMANDS.md`](COMMANDS.md)
4. Read source code: `chat.py`, `app.py`, `voice.py`
5. Try ingest, embeddings, custom knowledge base

### Expert (Full day)
1. Master all documentation
2. Customize code
3. Add offline LLM
4. Extend features
5. Deploy to cloud (optional)

---

## 📞 Quick Links

### Most Used Documents
- **First Time?** → [`GUI_QUICKSTART.md`](GUI_QUICKSTART.md)
- **Want Details?** → [`GUI_README.md`](GUI_README.md)
- **System Overview?** → [`COMPLETE_BUILD.md`](COMPLETE_BUILD.md)
- **Setup Issues?** → [`SETUP.md`](SETUP.md)
- **Commands?** → [`COMMANDS.md`](COMMANDS.md)

### Launch Options
- **Click & Go?** → `launch_drona.bat` (Windows)
- **Web Browser?** → `python app.py`
- **Desktop App?** → `python desktop_app.py`
- **Terminal?** → `python drona.py`

---

## ✅ You're Ready!

You have everything you need to:
- ✅ Launch and use Drona
- ✅ Chat with AI + your knowledge base
- ✅ Manage tasks and reminders
- ✅ Search documents
- ✅ Use voice control
- ✅ Access on multiple devices
- ✅ Keep your data private

**Next Step**: Pick a guide above and get started!

---

**Version**: Drona v1.0.0 | **Status**: ✅ Production Ready | **Updated**: 2024
