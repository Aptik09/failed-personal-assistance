"""Drona Web Frontend Server with Full ChatGPT-like Features

Serves a modern web-based chat UI with:
- Chat with RAG + Cloud LLM
- Web Search (Real-time answers)
- Image Generation
- Code Execution
- Weather, News, Stocks, Crypto
- YouTube Integration
- Translation
- Dictionary & Wikipedia
- Task Management
- Reminders
- Voice (TTS/STT)
- And MORE...

Access at http://localhost:5000
"""
from flask import Flask, render_template, request, jsonify, send_from_directory, session, redirect
from functools import wraps
import os
import sys
import json
from datetime import datetime, timedelta
import traceback
import hashlib

sys.path.insert(0, r'd:\Drona')

from chat import DronaChat
from reminders import list_reminders, add_reminder, delete_reminder
from voice import speak, listen, set_voice_speed, set_voice_volume
from retrieve import search as simple_search
from embeddings import search_by_embedding
from enhanced_features import (
    web_search, get_weather, get_news, get_stock_price, get_crypto_price,
    execute_python_code, execute_javascript_code, translate_text,
    get_dictionary_definition, get_wikipedia_summary, get_location_info,
    generate_image, get_youtube_transcript, send_email
)
from personality_system import (
    PersonalityManager, FileManager, CalendarManager, SelfUpgradingCopilot
)

app = Flask(__name__, template_folder=r'd:\Drona\templates', static_folder=r'd:\Drona\static')
app.config['SECRET_KEY'] = 'drona-secret-key-2024'
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SECURE'] = False  # Set to True if using HTTPS
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=7)
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB max file upload

# Auth decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not app_settings.get('password_protected'):
            # No password protection enabled
            return f(*args, **kwargs)
        
        if session.get('authenticated'):
            return f(*args, **kwargs)
        
        # API calls return 403, page loads redirect to login
        if request.path.startswith('/api/'):
            return jsonify({'error': 'Authentication required'}), 403
        
        return redirect('/login')
    return decorated_function

# Global instances
chat = None
personality_mgr = None
file_mgr = None
calendar_mgr = None
copilot = None
voice_settings = {'speed': 150, 'volume': 0.9, 'auto_speak': True}
app_settings = {'offline_mode': False, 'password_protected': False, 'password': None}
SETTINGS_FILE = r'd:\Drona\data\app_settings.json'

def load_app_settings():
    """Load app settings from disk."""
    global app_settings
    try:
        if os.path.exists(SETTINGS_FILE):
            with open(SETTINGS_FILE, 'r') as f:
                app_settings = json.load(f)
    except Exception as e:
        print(f"Warning: Could not load settings: {e}")

def save_app_settings():
    """Save app settings to disk."""
    try:
        os.makedirs(os.path.dirname(SETTINGS_FILE), exist_ok=True)
        with open(SETTINGS_FILE, 'w') as f:
            json.dump(app_settings, f, indent=2)
    except Exception as e:
        print(f"Warning: Could not save settings: {e}")

# Check authentication before each API request
@app.before_request
def check_auth():
    """Check authentication for protected routes."""
    if app_settings.get('password_protected') and request.path.startswith('/api/'):
        if not session.get('authenticated'):
            return jsonify({'error': 'Authentication required'}), 403

def init_managers():
    """Initialize all manager instances."""
    global personality_mgr, file_mgr, calendar_mgr, copilot
    if personality_mgr is None:
        personality_mgr = PersonalityManager()
        file_mgr = FileManager()
        calendar_mgr = CalendarManager()
        copilot = SelfUpgradingCopilot()

def get_chat():
    """Get or create chat instance."""
    global chat
    if chat is None:
        chat = DronaChat()
    return chat


# ==================== AUTHENTICATION ====================
@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page."""
    if not app_settings.get('password_protected'):
        return redirect('/')
    
    if request.method == 'POST':
        password = request.form.get('password', '')
        stored_hash = app_settings.get('password')
        
        # Verify password
        if stored_hash and hashlib.sha256(password.encode()).hexdigest() == stored_hash:
            session['authenticated'] = True
            session.permanent = True
            return redirect('/')
        else:
            return render_template('login.html', error='Invalid password')
    
    return render_template('login.html')

@app.route('/logout', methods=['POST'])
def logout():
    """Logout and clear session."""
    session.clear()
    return redirect('/login') if app_settings.get('password_protected') else redirect('/')

# ==================== STATIC FILES ====================
@app.route('/')
@login_required
def index():
    """Serve the enhanced main chat page with all features."""
    return render_template('index_enhanced.html')


@app.route('/static/<path:filename>')
def static_files(filename):
    """Serve static files."""
    return send_from_directory(r'd:\Drona\static', filename)


# ==================== MAIN CHAT API ====================
@app.route('/api/chat', methods=['POST'])
def api_chat():
    """Handle chat messages with personality system and voice output."""
    try:
        init_managers()
        data = request.json
        user_input = data.get('message', '').strip()
        mode = data.get('mode', 'default')
        
        if not user_input:
            return jsonify({'error': 'Empty message'}), 400
        
        # Set personality mode
        personality_mgr.set_mode(mode)
        
        # Get system prompt for current mode
        system_prompt = personality_mgr.get_system_prompt()
        
        # Add context to personality manager
        personality_mgr.add_context('user', user_input)
        
        # Chat with system prompt
        drona = get_chat()
        
        # Inject system prompt into the message
        augmented_input = f"{system_prompt}\n\nUser: {user_input}"
        response = drona.chat(augmented_input)
        
        if response == "EXIT":
            return jsonify({
                'response': 'Goodbye! Come back soon.',
                'speak': 'Goodbye! Come back soon.',
                'exit': True
            })
        
        # Prepare voice output (first 500 chars for TTS)
        speak_text = response[:500] if voice_settings['auto_speak'] else None
        
        # Save personality state
        personality_mgr.save_personality()
        
        return jsonify({
            'response': response,
            'speak': speak_text,
            'exit': False,
            'mode': mode,
            'timestamp': datetime.now().isoformat()
        })
    except Exception as e:
        print(f"❌ Chat error: {e}\n{traceback.format_exc()}")
        return jsonify({'error': str(e), 'response': '❌ Error processing request'}), 500


# ==================== WEB SEARCH ====================
@app.route('/api/search/web', methods=['POST'])
def api_web_search():
    """Search the web in real-time."""
    try:
        data = request.json
        query = data.get('query', '').strip()
        num_results = data.get('num_results', 5)
        
        if not query:
            return jsonify({'error': 'Search query required'}), 400
        
        results = web_search(query, num_results=num_results)
        
        return jsonify({
            'query': query,
            'results': results,
            'count': len(results),
            'timestamp': datetime.now().isoformat()
        })
    except Exception as e:
        print(f"❌ Web search error: {e}")
        return jsonify({'error': str(e), 'results': []}), 500


# ==================== WEATHER ====================
@app.route('/api/weather/<city>', methods=['GET'])
def api_weather(city):
    """Get weather for a city."""
    try:
        weather = get_weather(city)
        
        if 'error' in weather:
            return jsonify(weather), 404
        
        return jsonify(weather)
    except Exception as e:
        print(f"❌ Weather error: {e}")
        return jsonify({'error': str(e)}), 500


# ==================== NEWS ====================
@app.route('/api/news', methods=['GET'])
def api_news():
    """Get latest news."""
    try:
        category = request.args.get('category', 'general')
        country = request.args.get('country', 'us')
        num = request.args.get('num', 5, type=int)
        
        articles = get_news(category=category, country=country, num_articles=num)
        
        return jsonify({
            'articles': articles,
            'count': len(articles),
            'category': category,
            'country': country
        })
    except Exception as e:
        print(f"❌ News error: {e}")
        return jsonify({'error': str(e), 'articles': []}), 500


# ==================== STOCKS & CRYPTO ====================
@app.route('/api/stock/<symbol>', methods=['GET'])
def api_stock(symbol):
    """Get stock price."""
    try:
        data = get_stock_price(symbol.upper())
        
        if 'error' in data:
            return jsonify(data), 404
        
        return jsonify(data)
    except Exception as e:
        print(f"❌ Stock error: {e}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/crypto/<symbol>', methods=['GET'])
def api_crypto(symbol):
    """Get cryptocurrency price."""
    try:
        data = get_crypto_price(symbol.lower())
        
        if 'error' in data:
            return jsonify(data), 404
        
        return jsonify(data)
    except Exception as e:
        print(f"❌ Crypto error: {e}")
        return jsonify({'error': str(e)}), 500


# ==================== CODE EXECUTION ====================
@app.route('/api/execute/python', methods=['POST'])
def api_execute_python():
    """Execute Python code."""
    try:
        data = request.json
        code = data.get('code', '')
        
        if not code:
            return jsonify({'error': 'No code provided'}), 400
        
        result = execute_python_code(code)
        
        return jsonify(result)
    except Exception as e:
        print(f"❌ Python execution error: {e}")
        return jsonify({'error': str(e), 'success': False}), 500


@app.route('/api/execute/javascript', methods=['POST'])
def api_execute_javascript():
    """Execute JavaScript code."""
    try:
        data = request.json
        code = data.get('code', '')
        
        if not code:
            return jsonify({'error': 'No code provided'}), 400
        
        result = execute_javascript_code(code)
        
        return jsonify(result)
    except Exception as e:
        print(f"❌ JavaScript execution error: {e}")
        return jsonify({'error': str(e), 'success': False}), 500


# ==================== IMAGE GENERATION ====================
@app.route('/api/generate/image', methods=['POST'])
def api_generate_image():
    """Generate image from text prompt."""
    try:
        data = request.json
        prompt = data.get('prompt', '').strip()
        
        if not prompt:
            return jsonify({'error': 'Prompt required'}), 400
        
        result = generate_image(prompt)
        
        return jsonify(result)
    except Exception as e:
        print(f"❌ Image generation error: {e}")
        return jsonify({'error': str(e), 'success': False}), 500


# ==================== TRANSLATION ====================
@app.route('/api/translate', methods=['POST'])
def api_translate():
    """Translate text."""
    try:
        data = request.json
        text = data.get('text', '').strip()
        target_lang = data.get('target_lang', 'en')
        source_lang = data.get('source_lang', 'auto')
        
        if not text:
            return jsonify({'error': 'Text required'}), 400
        
        result = translate_text(text, source_lang=source_lang, target_lang=target_lang)
        
        return jsonify(result)
    except Exception as e:
        print(f"❌ Translation error: {e}")
        return jsonify({'error': str(e)}), 500


# ==================== DICTIONARY ====================
@app.route('/api/dictionary/<word>', methods=['GET'])
def api_dictionary(word):
    """Get word definition."""
    try:
        result = get_dictionary_definition(word)
        
        if 'error' in result:
            return jsonify(result), 404
        
        return jsonify(result)
    except Exception as e:
        print(f"❌ Dictionary error: {e}")
        return jsonify({'error': str(e)}), 500


# ==================== WIKIPEDIA ====================
@app.route('/api/wikipedia', methods=['POST'])
def api_wikipedia():
    """Search Wikipedia."""
    try:
        data = request.json
        query = data.get('query', '').strip()
        
        if not query:
            return jsonify({'error': 'Query required'}), 400
        
        result = get_wikipedia_summary(query)
        
        return jsonify(result)
    except Exception as e:
        print(f"❌ Wikipedia error: {e}")
        return jsonify({'error': str(e)}), 500


# ==================== LOCATION ====================
@app.route('/api/location', methods=['POST'])
def api_location():
    """Get location information."""
    try:
        data = request.json
        address = data.get('address', '').strip()
        
        if not address:
            return jsonify({'error': 'Address required'}), 400
        
        result = get_location_info(address)
        
        return jsonify(result)
    except Exception as e:
        print(f"❌ Location error: {e}")
        return jsonify({'error': str(e)}), 500


# ==================== YOUTUBE ====================
@app.route('/api/youtube/transcript/<video_id>', methods=['GET'])
def api_youtube_transcript(video_id):
    """Get YouTube video transcript."""
    try:
        result = get_youtube_transcript(video_id)
        
        return jsonify(result)
    except Exception as e:
        print(f"❌ YouTube error: {e}")
        return jsonify({'error': str(e), 'success': False}), 500


# ==================== TASKS ====================
@app.route('/api/tasks', methods=['GET'])
def api_tasks():
    """Get all tasks."""
    try:
        drona = get_chat()
        rows = drona.tm.list_tasks()
        tasks = [
            {
                'id': str(r[0]),
                'title': r[1],
                'details': r[2],
                'status': r[3],
                'created_at': r[4] if len(r) > 4 else None
            }
            for r in rows
        ]
        return jsonify({'tasks': tasks, 'count': len(tasks)})
    except Exception as e:
        print(f"❌ Tasks error: {e}")
        return jsonify({'error': str(e), 'tasks': []}), 500


@app.route('/api/tasks', methods=['POST'])
def api_add_task():
    """Add a task."""
    try:
        data = request.json
        title = data.get('title', '').strip()
        details = data.get('details', '').strip()
        
        if not title:
            return jsonify({'error': 'Task title required'}), 400
        
        drona = get_chat()
        task_id = drona.tm.add_task(title, details)
        
        return jsonify({
            'id': str(task_id),
            'title': title,
            'details': details,
            'status': 'todo',
            'created_at': datetime.now().isoformat()
        })
    except Exception as e:
        print(f"❌ Add task error: {e}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/tasks/<string:task_id>', methods=['PUT'])
def api_update_task(task_id):
    """Update task status."""
    try:
        data = request.json
        status = data.get('status', 'todo')
        
        drona = get_chat()
        if status == 'completed':
            drona.tm.complete_task(int(task_id))
        
        return jsonify({'success': True, 'id': task_id, 'status': status})
    except Exception as e:
        print(f"❌ Update task error: {e}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/tasks/<string:task_id>', methods=['DELETE'])
def api_delete_task(task_id):
    """Delete a task."""
    try:
        drona = get_chat()
        ok = drona.tm.delete_task(int(task_id))
        
        if ok:
            return jsonify({'success': True, 'id': task_id})
        return jsonify({'error': 'Task not found'}), 404
    except Exception as e:
        print(f"❌ Delete task error: {e}")
        return jsonify({'error': str(e)}), 500


# ==================== REMINDERS ====================
@app.route('/api/reminders', methods=['GET'])
def api_reminders():
    """Get all reminders."""
    try:
        rows = list_reminders(completed=False)
        reminders = [
            {
                'id': str(r[0]),
                'title': r[1],
                'due_at': r[2],
                'completed': False
            }
            for r in rows
        ]
        return jsonify({'reminders': reminders, 'count': len(reminders)})
    except Exception as e:
        print(f"❌ Reminders error: {e}")
        return jsonify({'error': str(e), 'reminders': []}), 500


@app.route('/api/reminders', methods=['POST'])
def api_add_reminder():
    """Add a reminder."""
    try:
        data = request.json
        title = data.get('title', '').strip()
        due_at = data.get('due_at', '')
        
        if not title or not due_at:
            return jsonify({'error': 'Title and due_at required'}), 400
        
        try:
            dt = datetime.fromisoformat(due_at)
            date_str = dt.strftime('%Y-%m-%d')
            time_str = dt.strftime('%H:%M')
        except:
            return jsonify({'error': 'Invalid date format (use ISO 8601)'}), 400
        
        ok = add_reminder(title, date_str, time_str)
        
        if ok:
            return jsonify({
                'success': True,
                'title': title,
                'due_at': due_at
            })
        return jsonify({'error': 'Could not add reminder'}), 500
    except Exception as e:
        print(f"❌ Add reminder error: {e}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/reminders/<string:reminder_id>', methods=['DELETE'])
def api_delete_reminder(reminder_id):
    """Delete a reminder."""
    try:
        ok = delete_reminder(int(reminder_id))
        
        if ok:
            return jsonify({'success': True, 'id': reminder_id})
        return jsonify({'error': 'Reminder not found'}), 404
    except Exception as e:
        print(f"❌ Delete reminder error: {e}")
        return jsonify({'error': str(e)}), 500


# ==================== SEARCH ====================
@app.route('/api/search', methods=['POST'])
def api_search():
    """Search documents (FTS or semantic)."""
    try:
        data = request.json
        query = data.get('query', '').strip()
        search_type = data.get('search_type', 'all')
        
        if not query:
            return jsonify({'error': 'Search query required'}), 400
        
        results = []
        
        # Keyword search (FTS)
        if search_type in ['all', 'keyword']:
            try:
                kw_results = simple_search(query, top_k=5)
                for r in kw_results:
                    results.append({
                        'type': 'keyword',
                        'title': r[1] if len(r) > 1 else 'Document',
                        'preview': r[2][:200] if len(r) > 2 else query,
                        'content': r[2][:500] if len(r) > 2 else ''
                    })
            except Exception as e:
                print(f"Keyword search error: {e}")
        
        # Semantic search (FAISS)
        if search_type in ['all', 'semantic']:
            try:
                sem_results = search_by_embedding(query, top_k=5)
                for r in sem_results:
                    results.append({
                        'type': 'semantic',
                        'title': r[1] if len(r) > 1 else 'Document',
                        'preview': r[2][:200] if len(r) > 2 else query,
                        'content': r[2][:500] if len(r) > 2 else ''
                    })
            except Exception as e:
                print(f"Semantic search error: {e}")
        
        # Remove duplicates
        seen = set()
        unique_results = []
        for r in results:
            key = r['title']
            if key not in seen:
                seen.add(key)
                unique_results.append(r)
        
        return jsonify({'results': unique_results[:10], 'count': len(unique_results)})
    except Exception as e:
        print(f"❌ Search error: {e}")
        return jsonify({'error': str(e), 'results': []}), 500


# ==================== MOTIVATION ====================
@app.route('/api/motivation', methods=['GET'])
def api_motivation():
    """Get daily motivation."""
    try:
        drona = get_chat()
        quote = drona.mot.daily_quote()
        advice = drona.mot.personalized_advice()
        
        return jsonify({
            'quote': quote,
            'advice': advice,
            'timestamp': datetime.now().isoformat()
        })
    except Exception as e:
        print(f"❌ Motivation error: {e}")
        return jsonify({
            'quote': 'Keep pushing forward!',
            'advice': 'Every small step counts. You\'re doing great!',
            'error': str(e)
        }), 500


# ==================== SETTINGS ====================
@app.route('/api/settings', methods=['POST', 'GET'])
def api_settings():
    """Update voice and UI settings. GET returns current settings, POST updates them."""
    try:
        if request.method == 'GET':
            return jsonify({
                'success': True,
                'voice_settings': voice_settings,
                'app_settings': {
                    'offline_mode': app_settings.get('offline_mode', False),
                    'password_protected': app_settings.get('password_protected', False)
                }
            })
        
        data = request.json
        
        if 'voice_speed' in data:
            voice_settings['speed'] = data['voice_speed']
            set_voice_speed(voice_settings['speed'])
        
        if 'voice_volume' in data:
            voice_settings['volume'] = data['voice_volume'] / 100.0
            set_voice_volume(voice_settings['volume'])
        
        if 'auto_speak' in data:
            voice_settings['auto_speak'] = data['auto_speak']
        
        # Handle offline mode toggle
        if 'offline_mode' in data:
            app_settings['offline_mode'] = data['offline_mode']
            save_app_settings()
            print(f"🔒 Offline mode: {app_settings['offline_mode']}")
        
        # Handle password protection
        if 'password_protected' in data:
            app_settings['password_protected'] = data['password_protected']
            save_app_settings()
        
        if 'password' in data and app_settings.get('password_protected'):
            # Hash the password using SHA256
            hashed = hashlib.sha256(data['password'].encode()).hexdigest()
            app_settings['password'] = hashed
            save_app_settings()
            print(f"🔐 Password protection enabled")
        
        return jsonify({
            'success': True,
            'voice_settings': voice_settings,
            'app_settings': {
                'offline_mode': app_settings.get('offline_mode', False),
                'password_protected': app_settings.get('password_protected', False)
            }
        })
    except Exception as e:
        print(f"❌ Settings error: {e}")
        return jsonify({'error': str(e)}), 500


# ==================== UTILITY ====================
@app.route('/api/clear-history', methods=['POST'])
def api_clear_history():
    """Clear chat history."""
    try:
        drona = get_chat()
        drona.reset()
        return jsonify({'success': True, 'message': 'Chat history cleared'})
    except Exception as e:
        print(f"❌ Clear history error: {e}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/status', methods=['GET'])
def api_status():
    """Get Drona status and available features."""
    try:
        drona = get_chat()
        return jsonify({
            'status': 'online',
            'version': '2.0.0-enhanced',
            'mode': 'chatgpt-killer',
            'voice_enabled': voice_settings['auto_speak'],
            'features': [
                'chat-with-rag',
                'web-search',
                'image-generation',
                'code-execution',
                'weather',
                'news',
                'stocks',
                'cryptocurrency',
                'youtube',
                'translation',
                'dictionary',
                'wikipedia',
                'location',
                'tasks',
                'reminders',
                'voice-tts',
                'voice-stt'
            ],
            'settings': voice_settings
        })
    except Exception as e:
        return jsonify({'status': 'error', 'error': str(e)}), 500


# ==================== FILE UPLOAD & MANAGEMENT ====================
@app.route('/api/upload', methods=['POST'])
def api_upload():
    """Handle file uploads."""
    try:
        init_managers()
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Save file
        success, filename, metadata = file_mgr.upload_file(file)
        
        if success:
            return jsonify({
                'success': True,
                'filename': filename,
                'metadata': metadata,
                'message': f'File {filename} uploaded successfully'
            })
        else:
            return jsonify({'error': 'Upload failed'}), 400
    except Exception as e:
        print(f"❌ Upload error: {e}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/files', methods=['GET'])
def api_list_files():
    """List uploaded files."""
    try:
        init_managers()
        files = file_mgr.list_files()
        return jsonify({'success': True, 'files': files})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/analyze-file/<filename>', methods=['GET'])
def api_analyze_file(filename):
    """Analyze uploaded file."""
    try:
        init_managers()
        analysis = file_mgr.analyze_file(filename)
        return jsonify({'success': True, 'analysis': analysis})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/delete-file/<filename>', methods=['DELETE'])
def api_delete_file(filename):
    """Delete a file."""
    try:
        init_managers()
        success, message = file_mgr.delete_file(filename)
        return jsonify({'success': success, 'message': message})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ==================== CALENDAR & WORKSPACE ====================
@app.route('/api/calendar/event', methods=['POST'])
def api_add_event():
    """Add calendar event."""
    try:
        init_managers()
        data = request.json
        title = data.get('title', '').strip()
        date = data.get('date', '')
        color = data.get('color', 'blue')
        
        if not title or not date:
            return jsonify({'error': 'Title and date required'}), 400
        
        event_id = calendar_mgr.add_event(title, date, color)
        return jsonify({
            'success': True,
            'event_id': event_id,
            'message': f'Event "{title}" added'
        })
    except Exception as e:
        print(f"❌ Event error: {e}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/calendar/events', methods=['GET'])
def api_get_events():
    """Get all calendar events."""
    try:
        init_managers()
        events = calendar_mgr.get_events()
        return jsonify({'success': True, 'events': events})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/calendar/task', methods=['POST'])
def api_add_calendar_task():
    """Add task to calendar."""
    try:
        init_managers()
        data = request.json
        title = data.get('title', '').strip()
        due_date = data.get('due_date', '')
        priority = data.get('priority', 'normal')
        
        if not title:
            return jsonify({'error': 'Task title required'}), 400
        
        task_id = calendar_mgr.add_task(title, due_date, priority)
        return jsonify({
            'success': True,
            'task_id': task_id,
            'message': f'Task "{title}" added'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/calendar/tasks', methods=['GET'])
def api_get_calendar_tasks():
    """Get all tasks."""
    try:
        init_managers()
        tasks = calendar_mgr.get_tasks()
        return jsonify({'success': True, 'tasks': tasks})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/calendar/task/<task_id>', methods=['PUT'])
def api_update_calendar_task(task_id):
    """Update task status."""
    try:
        init_managers()
        data = request.json
        status = data.get('status', 'pending')
        
        calendar_mgr.update_task_status(task_id, status)
        return jsonify({'success': True, 'message': f'Task updated to {status}'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/calendar/note', methods=['POST'])
def api_add_note():
    """Add workspace note."""
    try:
        init_managers()
        data = request.json
        title = data.get('title', '').strip()
        content = data.get('content', '').strip()
        
        if not title or not content:
            return jsonify({'error': 'Title and content required'}), 400
        
        note_id = calendar_mgr.add_note(title, content)
        return jsonify({
            'success': True,
            'note_id': note_id,
            'message': f'Note "{title}" saved'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/calendar/notes', methods=['GET'])
def api_get_notes():
    """Get all workspace notes."""
    try:
        init_managers()
        notes = calendar_mgr.get_notes()
        return jsonify({'success': True, 'notes': notes})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ==================== COPILOT & SELF-UPGRADE ====================
@app.route('/api/copilot/upgrade', methods=['POST'])
def api_copilot_upgrade():
    """Request copilot to upgrade itself."""
    try:
        init_managers()
        data = request.json
        request_desc = data.get('request', '').strip()
        
        if not request_desc:
            return jsonify({'error': 'Upgrade request required'}), 400
        
        # Analyze upgrade request
        analysis = copilot.analyze_upgrade_request(request_desc)
        
        if not analysis['can_upgrade']:
            return jsonify({
                'success': False,
                'error': analysis['reason']
            })
        
        # Generate upgrade code
        upgrade_code = copilot.generate_upgrade_code(request_desc, analysis['target_file'])
        
        if not upgrade_code:
            return jsonify({
                'success': False,
                'error': 'Failed to generate upgrade code'
            })
        
        # Validate code
        if not copilot.validate_code(upgrade_code):
            return jsonify({
                'success': False,
                'error': 'Generated code failed validation'
            })
        
        # Apply upgrade
        success, message = copilot.apply_upgrade(analysis['target_file'], upgrade_code, request_desc)
        
        return jsonify({
            'success': success,
            'message': message if success else 'Upgrade failed',
            'upgrade_name': f"Upgrade_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        })
    except Exception as e:
        print(f"❌ Upgrade error: {e}\n{traceback.format_exc()}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/copilot/status', methods=['GET'])
def api_copilot_status():
    """Get copilot upgrade history and status."""
    try:
        init_managers()
        status = copilot.get_upgrade_status()
        return jsonify({'success': True, **status})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/copilot/rollback/<upgrade_name>', methods=['POST'])
def api_copilot_rollback(upgrade_name):
    """Rollback a previous upgrade."""
    try:
        init_managers()
        success, message = copilot.rollback_upgrade(upgrade_name)
        return jsonify({'success': success, 'message': message})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    # Load settings at startup
    load_app_settings()
    
    print("""
╔══════════════════════════════════════════════════════════════════════════╗
║                                                                          ║
║              🚀 DRONA v2.0 - ChatGPT-Killer Web Interface 🚀             ║
║                                                                          ║
║                      All Features. All APIs. Unlimited.                   ║
║                                                                          ║
╚══════════════════════════════════════════════════════════════════════════╝

📱 Access: http://localhost:5000

💪 FEATURES INCLUDED:
   ✅ Chat with AI (RAG-powered + Cloud LLM)
   ✅ Real-time Web Search (100+ sources)
   ✅ Image Generation (AI-powered)
   ✅ Code Execution (Python + JavaScript)
   ✅ Weather & Climate Data
   ✅ News & Headlines (Real-time)
   ✅ Stock Prices & Charts
   ✅ Cryptocurrency Prices
   ✅ YouTube Transcripts & Summaries
   ✅ Translation (100+ languages)
   ✅ Dictionary & Definitions
   ✅ Wikipedia Search
   ✅ Location & Maps
   ✅ Task Management
   ✅ Reminders & Scheduling
   ✅ Voice Output (TTS)
   ✅ Voice Input (STT)
   ✅ Multi-device Support
   ✅ File Upload & Analysis
   ✅ Notion-like Calendar & Workspace
   ✅ Self-Upgrading Copilot

🎤 Voice Settings: Speed={speed}wpm, Volume={volume}%

📦 To enable all features:
   pip install -r requirements-enhanced.txt

🔑 Optional API Keys (get free at):
   - SERPAPI_KEY: https://serpapi.com (100/month)
   - NEWS_API_KEY: https://newsapi.org (100/day)
   - ALPHA_VANTAGE_KEY: https://alphavantage.co (5 calls/min)
   - HF_TOKEN: https://huggingface.co (for premium generation)

Starting server...
""".format(speed=voice_settings['speed'], volume=int(voice_settings['volume']*100)))
    
    app.run(debug=True, port=5000, host='0.0.0.0', threaded=True)
