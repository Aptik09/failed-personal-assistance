"""Drona Web Frontend Server with Voice Integration

Serves a modern web-based chat UI connected to the Drona backend.
Features: Chat with RAG, Tasks, Reminders, Search, Motivation, Voice (TTS/STT)
Access at http://localhost:5000

Usage:
  python app.py
"""
from flask import Flask, render_template, request, jsonify, send_from_directory
import os
import sys
import json
from datetime import datetime

sys.path.insert(0, r'd:\Drona')

from chat import DronaChat
from reminders import list_reminders, add_reminder, delete_reminder
from voice import speak, listen, set_voice_speed, set_voice_volume
from retrieve import search as simple_search
from embeddings import search_by_embedding

app = Flask(__name__, template_folder=r'd:\Drona\templates', static_folder=r'd:\Drona\static')
app.config['SECRET_KEY'] = 'drona-secret-key-2024'

# Global instances
chat = None
voice_settings = {'speed': 150, 'volume': 0.9, 'auto_speak': True}

def get_chat():
    """Get or create chat instance."""
    global chat
    if chat is None:
        chat = DronaChat()
    return chat


# ===== STATIC FILES & PAGES =====
@app.route('/')
def index():
    """Serve the main chat page."""
    return render_template('index.html')


@app.route('/static/<path:filename>')
def static_files(filename):
    """Serve static files."""
    return send_from_directory(r'd:\Drona\static', filename)


# ===== CHAT API =====
@app.route('/api/chat', methods=['POST'])
def api_chat():
    """Handle chat messages with voice output."""
    try:
        data = request.json
        user_input = data.get('message', '').strip()
        
        if not user_input:
            return jsonify({'error': 'Empty message'}), 400
        
        drona = get_chat()
        response = drona.chat(user_input)
        
        if response == "EXIT":
            return jsonify({
                'response': 'Goodbye! Come back soon.',
                'speak': 'Goodbye! Come back soon.',
                'exit': True
            })
        
        # Prepare voice output (first 500 chars for TTS)
        speak_text = response[:500] if voice_settings['auto_speak'] else None
        
        return jsonify({
            'response': response,
            'speak': speak_text,
            'exit': False,
            'timestamp': datetime.now().isoformat()
        })
    except Exception as e:
        print(f"❌ Chat error: {e}")
        return jsonify({'error': str(e), 'response': '❌ Error processing request'}), 500


# ===== TASKS API =====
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
        # Mark task as completed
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


# ===== REMINDERS API =====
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
        due_at = data.get('due_at', '')  # ISO format: "2024-01-20T15:30"
        
        if not title or not due_at:
            return jsonify({'error': 'Title and due_at required'}), 400
        
        # Parse datetime and split into date/time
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


# ===== SEARCH API =====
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


# ===== MOTIVATION API =====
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


# ===== VOICE SETTINGS API =====
@app.route('/api/settings', methods=['POST'])
def api_settings():
    """Update voice and UI settings."""
    try:
        data = request.json
        
        if 'voice_speed' in data:
            voice_settings['speed'] = data['voice_speed']
            set_voice_speed(voice_settings['speed'])
        
        if 'voice_volume' in data:
            voice_settings['volume'] = data['voice_volume'] / 100.0
            set_voice_volume(voice_settings['volume'])
        
        if 'auto_speak' in data:
            voice_settings['auto_speak'] = data['auto_speak']
        
        return jsonify({'success': True, 'settings': voice_settings})
    except Exception as e:
        print(f"❌ Settings error: {e}")
        return jsonify({'error': str(e)}), 500


# ===== UTILITY API =====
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
    """Get Drona status."""
    try:
        drona = get_chat()
        return jsonify({
            'status': 'online',
            'version': '1.0.0-web',
            'mode': 'hybrid',
            'voice_enabled': voice_settings['auto_speak'],
            'settings': voice_settings
        })
    except Exception as e:
        return jsonify({'status': 'error', 'error': str(e)}), 500


if __name__ == '__main__':
    print("""
╔══════════════════════════════════════════════════════════════╗
║          🚀 Drona Web Interface with Voice Support           ║
╚══════════════════════════════════════════════════════════════╝

📱 Access: http://localhost:5000
💬 Features:
   ✓ Chat with AI (RAG-powered, cloud LLM)
   ✓ Task Management
   ✓ Reminders & Scheduling
   ✓ Knowledge Base Search (FTS + Semantic)
   ✓ Daily Motivation
   ✓ Voice Output (TTS)
   ✓ Voice Input (STT) - Browser support required
   ✓ Multi-device (PC, Mobile, Tablet)

🎤 Voice Settings: Speed={speed}wpm, Volume={volume}%

Starting server...
""".format(speed=voice_settings['speed'], volume=int(voice_settings['volume']*100)))
    
    app.run(debug=True, port=5000, host='0.0.0.0')


#can i upload it in github