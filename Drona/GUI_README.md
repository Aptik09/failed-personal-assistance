# 🎨 Drona GUI - Web & Desktop Interface

Complete modern graphical user interface for Drona with voice support, multi-device access, and professional design.

## 🚀 Quick Start

### Web Interface
```bash
python app.py
# Then open: http://localhost:5000
```

### Desktop App (Native Window)
```bash
python desktop_app.py
```

### Mobile/Tablet (Same WiFi)
```
http://<your-computer-ip>:5000
# Example: http://192.168.1.100:5000
```

---

## 📱 Features

### Chat Interface
- **RAG-Powered AI Chat**: LLM responses enhanced with your knowledge base
- **Voice Output (TTS)**: Drona speaks every response (can be disabled)
- **Voice Input (STT)**: Click 🎤 to speak your questions
- **Rich Formatting**: Markdown support, code blocks, lists
- **Real-time**: Instant message delivery with streaming responses

### Task Management
- ✅ Create, view, complete, delete tasks
- 📝 Add detailed descriptions
- 🔄 Mark tasks as complete with one click
- 💾 Persistent storage (SQLite)

### Reminders
- 🔔 Schedule reminders with date/time
- ⏰ Due date display
- 🎯 Quick add/remove
- 📅 Integration with Drona's awareness

### Knowledge Base Search
- 🔍 **Keyword Search (FTS)**: Fast exact phrase matching
- 🧠 **Semantic Search**: Find related concepts using AI embeddings
- 📄 Search across: PDFs, text files, web articles, notes
- 🎯 Top results with preview

### Motivation
- ⭐ Daily inspiration quotes
- 💡 Personalized advice
- 🔄 Refresh anytime
- 🎭 Context-aware suggestions

### Voice Control
- 🎤 **Text-to-Speech**: All responses spoken automatically
- 🔊 **Voice Settings**: Adjust speed (50-300 wpm) and volume
- 🎙️ **Speech-to-Text**: Speak questions instead of typing
- 🔇 Toggle on/off anytime

---

## 🎮 Interface Guide

### Sidebar Navigation
```
🤖 Drona Logo
├── 💬 Chat (Main AI chat)
├── ✅ Tasks (Task manager)
├── 🔔 Reminders (Scheduler)
├── 🔍 Search (Knowledge base)
└── ⭐ Motivation (Daily boost)

Footer:
├── 🔊 Voice Toggle
└── ⚙️ Settings
```

### Chat View
```
[Chat Header] ← Shows online status
┌─────────────────────────────────────┐
│ 💬 Assistant messages (light bg)    │
│ Left-aligned, with blue left border │
├─────────────────────────────────────┤
│           Your messages (cyan bg)   │
│        Right-aligned, bold text     │
└─────────────────────────────────────┘
[Input] 🎤 [Type here...] [📤 Send]
```

### Settings Modal
- **Voice Speed**: 50-300 words per minute
- **Voice Volume**: 0-100%
- **Auto-speak**: Toggle automatic voice output
- **Dark Mode**: Permanent (enabled by default)
- **Export Data**: Download chat history as JSON
- **Clear History**: Reset all chat messages

---

## ⌨️ Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Enter` | Send message |
| `Shift+Enter` | New line in message |
| `Ctrl+K` | Focus search |
| `Escape` | Close settings |
| `1-5` | Quick nav (Chat, Tasks, Reminders, Search, Motivation) |

---

## 🎨 Design Features

### Color Scheme (Dark Theme)
- **Primary**: Cyan (#00d9ff) - Highlight & buttons
- **Secondary**: Pink (#ff006e) - Accents
- **Success**: Green (#00d084) - Confirmations
- **Background**: Very dark blue (#0a0e27)
- **Text**: White/light gray - High contrast

### Responsive Design
- ✅ Desktop (1200+ px)
- ✅ Tablet (768-1200 px)
- ✅ Mobile (< 768 px)
- ✅ Automatically collapses sidebar on small screens

### Animations & Effects
- Smooth transitions (0.3s ease)
- Message slide-in animation
- Hover state changes
- Loading spinner
- Pulse effect on online status

---

## 🔧 API Endpoints

All endpoints return JSON and support CORS.

### Chat
```
POST /api/chat
{
  "message": "Hello Drona"
}
→ {
  "response": "AI response",
  "speak": "TTS text",
  "exit": false
}
```

### Tasks
```
GET /api/tasks
→ { "tasks": [...], "count": 5 }

POST /api/tasks
{ "title": "Task", "details": "..." }
→ { "id": "1", "title": "...", "status": "todo" }

PUT /api/tasks/{id}
{ "status": "completed" }

DELETE /api/tasks/{id}
→ { "success": true }
```

### Reminders
```
GET /api/reminders
→ { "reminders": [...], "count": 3 }

POST /api/reminders
{ "title": "Reminder", "due_at": "2024-01-20T15:30" }

DELETE /api/reminders/{id}
→ { "success": true }
```

### Search
```
POST /api/search
{
  "query": "Python",
  "search_type": "all" | "keyword" | "semantic"
}
→ { "results": [...], "count": 5 }
```

### Motivation
```
GET /api/motivation
→ {
  "quote": "Inspirational quote...",
  "advice": "Personal advice..."
}
```

### Settings
```
POST /api/settings
{
  "voice_speed": 150,
  "voice_volume": 90,
  "auto_speak": true
}
→ { "success": true, "settings": {...} }
```

### Status
```
GET /api/status
→ {
  "status": "online",
  "version": "1.0.0-web",
  "mode": "hybrid",
  "voice_enabled": true
}
```

---

## 🌐 Multi-Device Access

### Same Computer
- **Web**: http://localhost:5000
- **Desktop**: `python desktop_app.py`
- **Browser**: Chrome, Firefox, Edge (recommended)

### Same Network (WiFi)
```bash
# On Drona computer:
python app.py

# On phone/tablet:
# Open browser → http://<computer-ip>:5000
# Find IP: ipconfig (Windows) or ifconfig (Mac/Linux)
```

### Requirements
- WiFi connection between devices
- Port 5000 accessible (not firewalled)
- Modern browser with WebSocket support

---

## 🎤 Voice Features

### Text-to-Speech (Offline)
- Powered by **pyttsx3** (system TTS engine)
- Works completely offline
- Supports voice speed and volume adjustment
- No API calls or internet required
- Built-in on Windows (SAPI5), Mac (NSSpeechSynthesizer), Linux (espeak)

### Speech-to-Text (Browser)
- Powered by **Web Speech API** (browser)
- Works in Chrome, Edge, Safari
- Requires microphone permission
- Transcribed locally in browser
- Optional cloud transcription fallback (Google Cloud)

### Voice Control Flow
```
User speaks → Browser captures audio → Transcribed to text
→ Sent as chat message → AI responds → Response spoken via TTS
```

---

## 📊 Architecture

### Frontend (Client-Side)
- **HTML5**: Semantic structure
- **CSS3**: Modern styling with variables
- **JavaScript (Vanilla)**: No frameworks, lightweight
- **Web APIs**: 
  - Fetch API (HTTP requests)
  - Web Speech API (voice)
  - Local Storage (settings)
  - Service Worker (offline support - planned)

### Backend (Server-Side)
- **Flask**: Lightweight Python web framework
- **PyQt5**: Desktop wrapper (optional)
- **SQLite**: Local data persistence
- **FAISS**: Vector search for embeddings
- **sentence-transformers**: AI embeddings
- **pyttsx3**: Text-to-speech engine

### Communication
```
Frontend ←→ Flask REST API ←→ DronaChat
                ↓
         Knowledge Base (SQLite)
         Task/Reminder DB (SQLite)
         LLM (OpenRouter Cloud or local llama.cpp)
         Voice Engine (pyttsx3)
```

---

## 🔐 Security & Privacy

### Local Storage
- All data stored locally (d:\Drona\*.db)
- Never uploaded to cloud unless explicitly sent
- Chat history saved locally only
- API key stored in config.json (keep secure!)

### No Tracking
- No analytics or telemetry
- No user data collection
- No ads or sponsored content
- 100% private by default

### Network Security
- Only connects to:
  - OpenRouter API (for LLM - optional, can use offline mode)
  - Your own localhost (web/desktop)
- HTTP on localhost (fine for local use)
- Use HTTPS proxy for external network

---

## 🚀 Performance Tips

### Optimize Chat Speed
1. Use semantic search for best RAG results
2. Keep knowledge base < 10,000 documents
3. Run Flask server on same machine as client
4. Increase voice speed if talking slow

### Reduce Latency
- Desktop app (PyQt5) is faster than web browser
- Localhost (127.0.0.1) is instant
- WiFi same network: ~50-100ms
- Reduce knowledge base size if slow

### Browser Optimization
- Use Chrome/Edge for best performance
- Clear cache periodically
- Disable unused browser extensions
- Use dedicated app instead of browser

---

## 🛠️ Troubleshooting

### Port 5000 Already in Use
```bash
# Find process using port 5000 (Windows)
netstat -ano | findstr :5000

# Kill process
taskkill /PID <PID> /F

# Or use different port:
# Edit app.py: app.run(port=5001)
```

### Voice Not Working
- Check system volume is on
- Verify pyttsx3 is installed: `pip show pyttsx3`
- Test TTS: `python voice.py`
- On Linux, install espeak: `sudo apt install espeak`

### Microphone Permission (STT)
- Chrome: Refresh page, allow when prompted
- Firefox: Preferences → Privacy → Permissions
- Safari: System Prefs → Security → Microphone

### Can't Connect on Mobile
- Check WiFi network (must be same)
- Verify firewall allows port 5000
- Try IP instead of hostname
- Restart Flask server

### Chat Too Slow
- Check API key is valid
- Verify internet connection (for cloud LLM)
- Try with smaller query
- Check knowledge base isn't too large

---

## 📦 File Structure

```
d:\Drona\
├── app.py                    # Flask web server
├── desktop_app.py           # PyQt5 desktop wrapper
├── voice.py                 # TTS/STT engine
│
├── templates/
│   └── index.html          # Main web UI
│
├── static/
│   ├── style.css           # Dark theme styling
│   └── script.js           # Frontend logic
│
├── chat.py                 # Chat with RAG
├── drona.py                # Core modules
├── reminders.py            # Reminder manager
├── retrieve.py             # FTS search
├── embeddings.py           # Semantic search
│
├── *.db                    # SQLite databases
├── config.json             # Settings & API key
└── chat_memory.json        # Chat history
```

---

## 📝 Configuration

### config.json
```json
{
  "api_key": "sk-or-v1-...",
  "llm_model": "mistral-7b",
  "api_endpoint": "https://openrouter.ai/api/v1",
  "voice_enabled": true,
  "voice_speed": 150,
  "voice_volume": 0.9
}
```

### Customize Settings
- Edit config.json directly
- Or use Settings modal in GUI (persists to backend)
- Restart Flask server to apply changes

---

## 🎓 Learning Resources

### Related Files
- **Chat Logic**: see `chat.py`
- **RAG System**: see `embeddings.py`, `retrieve.py`
- **Voice**: see `voice.py`
- **Backend**: see `app.py`
- **Frontend**: see `static/script.js`, `templates/index.html`

### Next Steps
1. Try asking Drona a question about your documents
2. Create tasks and reminders
3. Search your knowledge base
4. Test voice input/output
5. Customize settings

---

## 📞 Support

### Common Issues
- **Server won't start**: Check port 5000 not in use
- **No voice**: Verify pyttsx3 installed and working
- **Slow responses**: Check internet, API key, knowledge base size
- **Mobile can't connect**: Verify same WiFi, check firewall

### Debug Mode
```bash
# Run Flask with verbose logging
python app.py  # Already includes print statements

# Check Flask logs
# Look for "ERROR" messages in console
```

---

**Version**: 1.0.0 | **Last Updated**: 2024 | **Status**: ✅ Production Ready
