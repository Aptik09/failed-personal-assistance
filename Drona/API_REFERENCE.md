# 🔌 DRONA v2.0 - Complete API Reference

**Base URL:** `http://localhost:5000`

---

## 📋 ALL ENDPOINTS (30+)

### CHAT & CONVERSATION

#### 1. **Main Chat Endpoint**
```
POST /api/chat
Content-Type: application/json

Request:
{
  "message": "What is machine learning?"
}

Response (200):
{
  "response": "Machine learning is...",
  "speak": "Machine learning is...",  // First 500 chars for TTS
  "exit": false,
  "timestamp": "2024-11-26T10:30:45.123Z"
}
```

---

### WEB SEARCH & RESEARCH

#### 2. **Web Search (Real-time)**
```
POST /api/search/web
Content-Type: application/json

Request:
{
  "query": "latest AI breakthroughs 2024",
  "num_results": 5
}

Response (200):
{
  "query": "latest AI breakthroughs 2024",
  "results": [
    {
      "title": "OpenAI Releases GPT-5",
      "url": "https://...",
      "snippet": "OpenAI has announced...",
      "source": "DuckDuckGo"
    }
  ],
  "count": 5,
  "timestamp": "2024-11-26T10:30:45.123Z"
}
```

#### 3. **Wikipedia Search**
```
POST /api/wikipedia
Content-Type: application/json

Request:
{
  "query": "Artificial intelligence"
}

Response (200):
{
  "title": "Artificial intelligence",
  "extract": "Artificial intelligence (AI) is...",
  "url": "https://en.wikipedia.org/wiki/Artificial_intelligence",
  "source": "Wikipedia"
}

Response (404):
{
  "error": "Wikipedia article not found for \"query\""
}
```

---

### REAL-TIME DATA

#### 4. **Weather**
```
GET /api/weather/<city>

Example: GET /api/weather/london

Response (200):
{
  "city": "London",
  "country": "United Kingdom",
  "temperature": 12.5,
  "feels_like": 11.2,
  "humidity": 75,
  "wind_speed": 15.3,
  "precipitation": 0.5,
  "weather": "Rainy",
  "timestamp": "2024-11-26T10:30:45.123Z"
}

Response (404):
{
  "error": "City london not found"
}
```

#### 5. **Cryptocurrency Prices**
```
GET /api/crypto/<symbol>

Example: GET /api/crypto/bitcoin

Response (200):
{
  "symbol": "bitcoin",
  "price_usd": 42500.50,
  "market_cap_usd": 830000000000,
  "24h_volume": 25000000000,
  "24h_change": 3.25,
  "source": "CoinGecko"
}

Common symbols:
- bitcoin, ethereum, cardano, solana, ripple, dogecoin, etc.
```

#### 6. **Stock Prices**
```
GET /api/stock/<symbol>

Example: GET /api/stock/AAPL

Response (200):
{
  "symbol": "AAPL",
  "price": "189.95",
  "change": "2.50",
  "change_percent": "1.33%",
  "source": "Yahoo Finance"
}

Common symbols:
- AAPL, GOOGL, MSFT, TSLA, AMZN, META, NVDA, etc.
```

#### 7. **News Headlines**
```
GET /api/news?category=<category>&country=<country>&num=<count>

Parameters:
- category: general, business, technology, health, science, sports (default: general)
- country: us, uk, de, fr, in, jp, etc. (default: us)
- num: 1-100 (default: 5)

Example: GET /api/news?category=technology&country=us&num=5

Response (200):
{
  "articles": [
    {
      "title": "Google Announces New AI Model",
      "source": "TechCrunch",
      "url": "https://...",
      "image": "https://...",
      "published_at": "2024-11-26T10:00:00Z",
      "description": "Google has unveiled a revolutionary..."
    }
  ],
  "count": 5,
  "category": "technology",
  "country": "us"
}
```

---

### CODE EXECUTION

#### 8. **Execute Python Code**
```
POST /api/execute/python
Content-Type: application/json

Request:
{
  "code": "
import math
print(math.sqrt(16))
print('Hello World')
"
}

Response (200):
{
  "success": true,
  "output": "4.0\nHello World\n",
  "error": "",
  "language": "Python3"
}

Response (500 - on runtime error):
{
  "success": false,
  "output": "",
  "error": "NameError: name 'x' is not defined",
  "language": "Python3"
}

Supported: All Python 3 libraries (NumPy, Pandas, etc.)
```

#### 9. **Execute JavaScript Code**
```
POST /api/execute/javascript
Content-Type: application/json

Request:
{
  "code": "
const sum = (a, b) => a + b;
console.log(sum(5, 3));
"
}

Response (200):
{
  "success": true,
  "output": "8\n",
  "error": "",
  "language": "JavaScript"
}
```

---

### CONTENT GENERATION

#### 10. **Generate Image**
```
POST /api/generate/image
Content-Type: application/json

Request:
{
  "prompt": "A beautiful sunset over mountains, oil painting style"
}

Response (200):
{
  "success": true,
  "prompt": "A beautiful sunset over mountains...",
  "image_url": "Generated (save locally)",
  "note": "Image generated. Save it locally."
}

Response (429 - rate limited):
{
  "success": false,
  "error": "Image generation rate limited. Try again later."
}
```

---

### TRANSLATION & LANGUAGE

#### 11. **Translate Text**
```
POST /api/translate
Content-Type: application/json

Request:
{
  "text": "Hello, how are you?",
  "target_lang": "es",
  "source_lang": "en"
}

Response (200):
{
  "success": true,
  "original": "Hello, how are you?",
  "translated": "Hola, ¿cómo estás?",
  "source_lang": "en",
  "target_lang": "es"
}

Language codes: en, es, fr, de, it, pt, ru, zh, ja, ko, etc.
```

#### 12. **Dictionary Definition**
```
GET /api/dictionary/<word>

Example: GET /api/dictionary/serendipity

Response (200):
{
  "word": "serendipity",
  "pronunciation": "/ˌserənˈdɪpɪti/",
  "meanings": [
    {
      "part_of_speech": "noun",
      "definitions": [
        "The occurrence of events by chance in a happy or beneficial way",
        "Finding something good without looking for it"
      ]
    }
  ],
  "source": "Free Dictionary"
}

Response (404):
{
  "error": "Word \"xyz\" not found"
}
```

---

### VIDEO & MEDIA

#### 13. **YouTube Transcript**
```
GET /api/youtube/transcript/<video_id>

Example: GET /api/youtube/transcript/dQw4w9WgXcQ

Response (200):
{
  "success": true,
  "video_id": "dQw4w9WgXcQ",
  "transcript": "We're no strangers to love...",
  "length": 5432
}

Response (400):
{
  "success": false,
  "error": "No transcript found for this video"
}

How to get video_id:
- From URL: youtube.com/watch?v=VIDEO_ID
```

---

### LOCATION & MAPPING

#### 14. **Location Lookup**
```
POST /api/location
Content-Type: application/json

Request:
{
  "address": "Eiffel Tower, Paris"
}

Response (200):
{
  "address": "Eiffel Tower, 5 Avenue Anatole France, 75007 Paris, France",
  "latitude": 48.8584,
  "longitude": 2.2945,
  "type": "amenity",
  "source": "OpenStreetMap"
}

Response (404):
{
  "error": "Location not found"
}
```

---

### TASKS & PRODUCTIVITY

#### 15. **Get All Tasks**
```
GET /api/tasks

Response (200):
{
  "tasks": [
    {
      "id": "1",
      "title": "Learn Python",
      "details": "Complete 5 projects",
      "status": "todo",
      "created_at": "2024-11-26T09:00:00Z"
    }
  ],
  "count": 1
}
```

#### 16. **Add Task**
```
POST /api/tasks
Content-Type: application/json

Request:
{
  "title": "Complete project proposal",
  "details": "Submit by Friday, include timeline and budget"
}

Response (201):
{
  "id": "2",
  "title": "Complete project proposal",
  "details": "Submit by Friday, include timeline and budget",
  "status": "todo",
  "created_at": "2024-11-26T10:30:00Z"
}
```

#### 17. **Update Task Status**
```
PUT /api/tasks/<task_id>
Content-Type: application/json

Request:
{
  "status": "completed"
}

Response (200):
{
  "success": true,
  "id": "1",
  "status": "completed"
}

Valid statuses: todo, completed, in-progress, pending
```

#### 18. **Delete Task**
```
DELETE /api/tasks/<task_id>

Response (200):
{
  "success": true,
  "id": "1"
}

Response (404):
{
  "error": "Task not found"
}
```

---

### REMINDERS & SCHEDULING

#### 19. **Get All Reminders**
```
GET /api/reminders

Response (200):
{
  "reminders": [
    {
      "id": "1",
      "title": "Team meeting",
      "due_at": "2024-11-26T14:00:00Z",
      "completed": false
    }
  ],
  "count": 1
}
```

#### 20. **Add Reminder**
```
POST /api/reminders
Content-Type: application/json

Request:
{
  "title": "Call Mom",
  "due_at": "2024-11-27T18:00:00Z"
}

Response (201):
{
  "success": true,
  "title": "Call Mom",
  "due_at": "2024-11-27T18:00:00Z"
}

Date format: ISO 8601 (2024-11-27T18:00:00Z)
```

#### 21. **Delete Reminder**
```
DELETE /api/reminders/<reminder_id>

Response (200):
{
  "success": true,
  "id": "1"
}
```

---

### KNOWLEDGE BASE

#### 22. **Search Knowledge Base**
```
POST /api/search
Content-Type: application/json

Request:
{
  "query": "machine learning models",
  "search_type": "all"  // or "keyword" or "semantic"
}

Response (200):
{
  "results": [
    {
      "type": "keyword",
      "title": "ML Basics.pdf",
      "preview": "Machine learning models are algorithms...",
      "content": "Machine learning models are algorithms that learn from data..."
    },
    {
      "type": "semantic",
      "title": "Neural Networks.md",
      "preview": "Deep learning uses neural networks...",
      "content": "Deep learning uses artificial neural networks..."
    }
  ],
  "count": 2
}

Search types:
- "keyword": Exact phrase matching (FTS)
- "semantic": Meaning-based (FAISS embeddings)
- "all": Both combined
```

---

### SETTINGS & PERSONALIZATION

#### 23. **Update Voice Settings**
```
POST /api/settings
Content-Type: application/json

Request:
{
  "voice_speed": 180,
  "voice_volume": 85,
  "auto_speak": true
}

Response (200):
{
  "success": true,
  "settings": {
    "speed": 180,
    "volume": 0.85,
    "auto_speak": true
  }
}

Parameters:
- voice_speed: 50-300 (words per minute, default: 150)
- voice_volume: 0-100 (percentage, default: 90)
- auto_speak: true/false (default: true)
```

---

### SYSTEM & STATUS

#### 24. **Get System Status**
```
GET /api/status

Response (200):
{
  "status": "online",
  "version": "2.0.0-enhanced",
  "mode": "chatgpt-killer",
  "voice_enabled": true,
  "features": [
    "chat-with-rag",
    "web-search",
    "image-generation",
    "code-execution",
    "weather",
    "news",
    "stocks",
    "cryptocurrency",
    "youtube",
    "translation",
    "dictionary",
    "wikipedia",
    "location",
    "tasks",
    "reminders",
    "voice-tts",
    "voice-stt"
  ],
  "settings": {
    "speed": 150,
    "volume": 0.9,
    "auto_speak": true
  }
}
```

#### 25. **Clear Chat History**
```
POST /api/clear-history

Response (200):
{
  "success": true,
  "message": "Chat history cleared"
}
```

---

### MOTIVATION & WELLNESS

#### 26. **Get Daily Motivation**
```
GET /api/motivation

Response (200):
{
  "quote": "The future belongs to those who believe in the beauty of their dreams.",
  "advice": "Today, focus on one important task and give it your full attention.",
  "timestamp": "2024-11-26T10:30:45.123Z"
}
```

---

## 🔐 ERROR HANDLING

### Common Response Codes

| Code | Meaning | Example |
|------|---------|---------|
| 200 | Success | Chat completed |
| 201 | Created | Task/reminder added |
| 400 | Bad Request | Missing required field |
| 404 | Not Found | Word in dictionary not found |
| 429 | Rate Limited | Too many API calls |
| 500 | Server Error | Internal error |

### Example Error Response
```json
{
  "error": "City not found",
  "status": 404
}
```

---

## 🚀 USAGE EXAMPLES

### Example 1: Weather + News + Chat
```bash
# Get weather
curl http://localhost:5000/api/weather/london

# Get news
curl http://localhost:5000/api/news?category=technology

# Chat about it
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"What is the weather in London and latest tech news?"}'
```

### Example 2: Code Learning
```bash
# Execute Python code
curl -X POST http://localhost:5000/api/execute/python \
  -H "Content-Type: application/json" \
  -d '{"code":"print(2+2)"}'
```

### Example 3: Research
```bash
# Search Wikipedia
curl -X POST http://localhost:5000/api/wikipedia \
  -H "Content-Type: application/json" \
  -d '{"query":"Quantum computing"}'

# Search web
curl -X POST http://localhost:5000/api/search/web \
  -H "Content-Type: application/json" \
  -d '{"query":"Quantum computers 2024","num_results":5}'

# Translate
curl -X POST http://localhost:5000/api/translate \
  -H "Content-Type: application/json" \
  -d '{"text":"Hello world","target_lang":"es"}'
```

---

## 📊 Rate Limits

Free API tier rate limits (approximate):

| Service | Free Tier | Limit |
|---------|-----------|-------|
| DuckDuckGo | Unlimited | None |
| OpenWeather | Unlimited | None |
| CoinGecko | Unlimited | None |
| Free Dictionary | Unlimited | None |
| Wikipedia | Unlimited | None |
| Piston (Code) | Unlimited | 10s timeout |
| NewsAPI | 100/day | 100 requests/day |
| YouTube API | 10k/day | 10,000 quota/day |
| SerpAPI | 100/month | 100 requests/month |

---

## 🔑 Authentication

**No authentication required for core features!**

Optional API keys (set in environment):
- `SERPAPI_KEY` - For premium Google search
- `NEWS_API_KEY` - For full news access
- `ALPHA_VANTAGE_KEY` - For stock data
- `HF_TOKEN` - For better image generation

---

## 📱 Client Example (JavaScript)

```javascript
// Chat
fetch('/api/chat', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ message: 'What is AI?' })
})
.then(r => r.json())
.then(data => console.log(data.response));

// Weather
fetch('/api/weather/london')
  .then(r => r.json())
  .then(data => console.log(data.temperature));

// Code execution
fetch('/api/execute/python', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ code: 'print("Hello")' })
})
.then(r => r.json())
.then(data => console.log(data.output));
```

---

## 🎯 Quick Start Checklist

- [ ] Install packages: `pip install -r requirements-enhanced.txt`
- [ ] Start server: `python app_enhanced.py`
- [ ] Open browser: `http://localhost:5000`
- [ ] Test chat: Ask any question
- [ ] Test web search: Ask for current events
- [ ] Test code: Click "Run Code" on any code example
- [ ] Test weather: Ask "What's the weather in [city]?"
- [ ] Test crypto: Ask "Bitcoin price?"
- [ ] Customize settings: Adjust voice speed/volume
- [ ] Multi-device: Use phone on same WiFi

---

## 📞 Support

For issues:
1. Check `/api/status` endpoint
2. Check server logs
3. Install missing packages
4. Restart server

```bash
# Restart
Ctrl+C (stop server)
python app_enhanced.py (start again)
```

---

**Happy coding with Drona v2.0! 🚀**
