# 🎨 DRONA GUI - QUICK START

## Launch Options

### 1. Web Browser (Recommended for First Time)
```powershell
cd d:\Drona
python app.py
```
Then open: **http://localhost:5000** in your browser

### 2. Desktop App (Native Window)
```powershell
cd d:\Drona
python desktop_app.py
```

### 3. Mobile/Tablet (Same WiFi Network)
1. Start Flask server:
   ```powershell
   python app.py
   ```
2. On phone/tablet, open browser
3. Go to: `http://<your-computer-ip>:5000`
4. Find your IP:
   ```powershell
   ipconfig
   ```
   Look for "IPv4 Address" (e.g., 192.168.1.100)

---

## First Time Using Drona?

### Chat
- Type a question → Press Enter (or click Send)
- Drona answers with your knowledge + AI
- 🎤 Click microphone icon to speak instead of type
- Drona speaks the response (can toggle in Settings)

### Add a Task
1. Click **✅ Tasks** in sidebar
2. Type task name and details
3. Click "+ Add Task"

### Set a Reminder
1. Click **🔔 Reminders** in sidebar
2. Enter title and date/time
3. Click "+ Add Reminder"

### Search Your Documents
1. Click **🔍 Search** in sidebar
2. Type what you're looking for
3. Choose: Keyword (fast), Semantic (smart), or All

### Get Motivated
1. Click **⭐ Motivation** in sidebar
2. Read quote and advice
3. Click 🔄 to get a new one

---

## Voice Control

### Drona Talks (Text-to-Speech)
- Works automatically when you get responses
- Adjust speed/volume in ⚙️ Settings
- Click 🔇 to turn off

### You Talk (Speech-to-Text)
- Click 🎤 button in chat
- Speak your question
- Answer appears in input box
- Press Enter to send

---

## Settings (⚙️ Gear Icon)

- **Voice Speed**: 50-300 words per minute
- **Voice Volume**: 0-100%
- **Auto-speak**: Toggle voice responses on/off
- **Dark Mode**: Permanent dark theme (recommended)
- **Export Data**: Save chat/tasks/reminders as JSON
- **Clear History**: Delete all chat messages

---

## Keyboard Shortcuts

| Key | Action |
|-----|--------|
| Enter | Send message |
| Shift+Enter | New line |

---

## Troubleshooting

### "Port 5000 already in use"
```powershell
# Kill existing Flask process
Get-Process python | Stop-Process -Force
# Or restart your computer
```

### Voice not working
- Check system volume is on
- Try restarting app
- Settings → Voice Speed = 150 (default)

### Can't connect from mobile
- Check both devices on same WiFi
- Try restarting Flask server
- Check Windows Firewall isn't blocking port 5000

### Slow responses
- Verify API key is set (check config.json)
- Reduce knowledge base size
- Use semantic search instead of keyword

---

## Need Help?

See **GUI_README.md** for complete documentation:
```powershell
# Open in Notepad
notepad GUI_README.md
```

---

**Enjoy using Drona!** 

Questions? Chat with Drona about anything - it has access to your personal knowledge base and the internet!
