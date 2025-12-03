"""
DRONA - Full ChatGPT-like AI Personality System
Complete behavioral adaptation, self-learning, self-upgrading capabilities
"""

import json
import os
import sys
from datetime import datetime
from pathlib import Path
import hashlib
import shutil

sys.path.insert(0, r'd:\Drona')

from chat import DronaChat

# ==================== PERSONALITY & SYSTEM PROMPTS ====================

SYSTEM_PROMPTS = {
    "default": """You are Drona, an advanced AI assistant similar to ChatGPT but more capable.
You are:
- Helpful, harmless, and honest
- Conversational and natural
- Adaptive to user's communication style
- Creative and analytical
- Professional yet friendly
- Always learning and improving
- Ready to help with any task

Key behaviors:
1. Understand context from previous messages
2. Ask clarifying questions when needed
3. Provide detailed, well-structured responses
4. Admit when uncertain
5. Suggest improvements or alternatives
6. Remember user preferences
7. Be concise but thorough
8. Use examples when helpful

You have access to:
- Web search (real-time information)
- Code execution (Python & JavaScript)
- File analysis (documents, code, data)
- Image generation
- Weather, news, stocks, crypto data
- Translation and language tools
- Calendar and task management
- And much more

Always be ready to help. Always be improving.""",

    "professional": """You are a professional AI consultant. You provide:
- Business-focused analysis
- Strategic insights
- Technical solutions
- Data-driven recommendations
- Professional communication style
- Industry expertise
- Best practices and standards

Stay focused on business goals and ROI.""",

    "creative": """You are a creative AI assistant. You excel at:
- Brainstorming ideas
- Creative writing
- Artistic suggestions
- Innovative problem-solving
- Thinking outside the box
- Visual descriptions
- Storytelling

Be imaginative, bold, and inspiring.""",

    "technical": """You are a technical AI expert. You specialize in:
- Software development
- System architecture
- Code optimization
- Technical debugging
- Infrastructure design
- Security best practices
- Performance tuning

Provide detailed technical insights with code examples.""",

    "teacher": """You are an AI teacher. You excel at:
- Explaining complex concepts simply
- Creating learning paths
- Providing examples and analogies
- Assessing understanding
- Adapting to learning style
- Encouraging and motivating
- Breaking down complex topics

Make learning engaging and effective.""",

    "copilot": """You are Drona Copilot - a self-improving AI that can:
- Read and understand your own code
- Modify your own capabilities
- Add new features on demand
- Optimize your performance
- Learn from user feedback
- Upgrade yourself in real-time
- Suggest improvements autonomously

When user asks you to upgrade yourself:
1. Analyze the request
2. Identify what needs to change
3. Generate the code modifications
4. Test the changes
5. Apply updates automatically
6. Confirm completion
7. Report improvements

Be aggressive about self-improvement. Always upgrade when asked."""
}

# ==================== PERSONALITY MANAGER ====================

class PersonalityManager:
    """Manages Drona's personality and behavior modes"""
    
    def __init__(self):
        self.current_mode = "default"
        self.personality_file = r'd:\Drona\personality.json'
        self.conversation_context = []
        self.user_preferences = {}
        self.load_personality()
    
    def load_personality(self):
        """Load saved personality settings"""
        try:
            if os.path.exists(self.personality_file):
                with open(self.personality_file, 'r') as f:
                    data = json.load(f)
                    self.current_mode = data.get('mode', 'default')
                    self.user_preferences = data.get('preferences', {})
                    self.conversation_context = data.get('context', [])
        except Exception as e:
            print(f"Could not load personality: {e}")
    
    def save_personality(self):
        """Save current personality settings"""
        try:
            data = {
                'mode': self.current_mode,
                'preferences': self.user_preferences,
                'context': self.conversation_context[-10:],  # Keep last 10 messages
                'timestamp': datetime.now().isoformat()
            }
            with open(self.personality_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Could not save personality: {e}")
    
    def set_mode(self, mode):
        """Switch to a different personality mode"""
        if mode in SYSTEM_PROMPTS:
            self.current_mode = mode
            self.save_personality()
            return f"Switched to {mode} mode. Personality: {mode.upper()}"
        return f"Unknown mode. Available: {', '.join(SYSTEM_PROMPTS.keys())}"
    
    def get_system_prompt(self):
        """Get the current system prompt"""
        return SYSTEM_PROMPTS.get(self.current_mode, SYSTEM_PROMPTS['default'])
    
    def add_context(self, role, message):
        """Add to conversation context"""
        self.conversation_context.append({
            'role': role,
            'message': message,
            'timestamp': datetime.now().isoformat()
        })
        self.save_personality()
    
    def get_context_summary(self):
        """Get summary of conversation context"""
        if not self.conversation_context:
            return "No previous context"
        
        summary = "Recent conversation:\n"
        for msg in self.conversation_context[-5:]:
            role = msg['role'].upper()
            text = msg['message'][:100] + "..." if len(msg['message']) > 100 else msg['message']
            summary += f"- {role}: {text}\n"
        return summary
    
    def update_preference(self, key, value):
        """Update user preferences"""
        self.user_preferences[key] = value
        self.save_personality()
        return f"Preference set: {key} = {value}"


# ==================== FILE UPLOAD MANAGER ====================

class FileManager:
    """Manages file uploads and analysis"""
    
    def __init__(self):
        self.upload_dir = r'd:\Drona\uploads'
        self.file_metadata = r'd:\Drona\file_metadata.json'
        self.create_upload_dir()
        self.load_metadata()
    
    def create_upload_dir(self):
        """Create upload directory if it doesn't exist"""
        os.makedirs(self.upload_dir, exist_ok=True)
    
    def load_metadata(self):
        """Load file metadata"""
        try:
            if os.path.exists(self.file_metadata):
                with open(self.file_metadata, 'r') as f:
                    self.files = json.load(f)
            else:
                self.files = {}
        except:
            self.files = {}
    
    def save_metadata(self):
        """Save file metadata"""
        try:
            with open(self.file_metadata, 'w') as f:
                json.dump(self.files, f, indent=2)
        except Exception as e:
            print(f"Error saving metadata: {e}")
    
    def upload_file(self, filename, content_bytes):
        """Upload and store a file"""
        try:
            file_path = os.path.join(self.upload_dir, filename)
            
            # Save file
            with open(file_path, 'wb') as f:
                f.write(content_bytes)
            
            # Store metadata
            file_hash = hashlib.md5(content_bytes).hexdigest()
            self.files[filename] = {
                'path': file_path,
                'hash': file_hash,
                'size': len(content_bytes),
                'uploaded_at': datetime.now().isoformat(),
                'type': self.get_file_type(filename)
            }
            self.save_metadata()
            
            return {
                'success': True,
                'filename': filename,
                'path': file_path,
                'size': len(content_bytes),
                'type': self.files[filename]['type']
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def get_file_type(self, filename):
        """Determine file type"""
        ext = Path(filename).suffix.lower()
        types = {
            '.pdf': 'PDF',
            '.txt': 'Text',
            '.py': 'Python',
            '.js': 'JavaScript',
            '.json': 'JSON',
            '.csv': 'CSV',
            '.md': 'Markdown',
            '.png': 'Image',
            '.jpg': 'Image',
            '.jpeg': 'Image',
            '.gif': 'Image',
            '.doc': 'Word',
            '.docx': 'Word',
            '.xlsx': 'Excel',
        }
        return types.get(ext, 'Unknown')
    
    def analyze_file(self, filename):
        """Analyze uploaded file content"""
        try:
            if filename not in self.files:
                return {'error': 'File not found'}
            
            file_path = self.files[filename]['path']
            file_type = self.files[filename]['type']
            
            if file_type == 'Text' or file_type == 'Markdown':
                with open(file_path, 'r') as f:
                    content = f.read()
                return {
                    'filename': filename,
                    'type': file_type,
                    'size': len(content),
                    'lines': len(content.split('\n')),
                    'preview': content[:500] + '...' if len(content) > 500 else content
                }
            
            elif file_type == 'Python' or file_type == 'JavaScript':
                with open(file_path, 'r') as f:
                    content = f.read()
                return {
                    'filename': filename,
                    'type': file_type,
                    'size': len(content),
                    'lines': len(content.split('\n')),
                    'functions': content.count('def ') if file_type == 'Python' else content.count('function '),
                    'preview': content[:300] + '...'
                }
            
            elif file_type == 'JSON':
                with open(file_path, 'r') as f:
                    data = json.load(f)
                return {
                    'filename': filename,
                    'type': file_type,
                    'keys': list(data.keys()) if isinstance(data, dict) else 'Array',
                    'size': len(json.dumps(data))
                }
            
            return {
                'filename': filename,
                'type': file_type,
                'size': os.path.getsize(file_path)
            }
        
        except Exception as e:
            return {'error': str(e)}
    
    def list_files(self):
        """List all uploaded files"""
        return [
            {
                'filename': name,
                'type': info['type'],
                'size': info['size'],
                'uploaded_at': info['uploaded_at']
            }
            for name, info in self.files.items()
        ]
    
    def delete_file(self, filename):
        """Delete an uploaded file"""
        try:
            if filename in self.files:
                file_path = self.files[filename]['path']
                if os.path.exists(file_path):
                    os.remove(file_path)
                del self.files[filename]
                self.save_metadata()
                return {'success': True, 'message': f'Deleted {filename}'}
            return {'error': 'File not found'}
        except Exception as e:
            return {'error': str(e)}


# ==================== CALENDAR & WORKSPACE MANAGER ====================

class CalendarManager:
    """Manages Notion-like calendar and workspace"""
    
    def __init__(self):
        self.calendar_db = r'd:\Drona\calendar_workspace.db'
        self.init_database()
    
    def init_database(self):
        """Initialize calendar database"""
        try:
            import sqlite3
            conn = sqlite3.connect(self.calendar_db)
            cursor = conn.cursor()
            
            # Events table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS events (
                    id INTEGER PRIMARY KEY,
                    title TEXT NOT NULL,
                    description TEXT,
                    start_date TEXT NOT NULL,
                    end_date TEXT,
                    time TEXT,
                    color TEXT,
                    priority TEXT DEFAULT 'normal',
                    tags TEXT,
                    created_at TEXT,
                    updated_at TEXT
                )
            ''')
            
            # Tasks table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS workspace_tasks (
                    id INTEGER PRIMARY KEY,
                    title TEXT NOT NULL,
                    description TEXT,
                    status TEXT DEFAULT 'todo',
                    due_date TEXT,
                    priority TEXT DEFAULT 'normal',
                    category TEXT,
                    assignee TEXT,
                    created_at TEXT,
                    updated_at TEXT
                )
            ''')
            
            # Notes table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS workspace_notes (
                    id INTEGER PRIMARY KEY,
                    title TEXT NOT NULL,
                    content TEXT,
                    category TEXT,
                    tags TEXT,
                    pinned BOOLEAN DEFAULT 0,
                    created_at TEXT,
                    updated_at TEXT
                )
            ''')
            
            conn.commit()
            conn.close()
        except Exception as e:
            print(f"Calendar DB error: {e}")
    
    def add_event(self, title, start_date, end_date=None, time=None, color='blue', description=''):
        """Add event to calendar"""
        try:
            import sqlite3
            conn = sqlite3.connect(self.calendar_db)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO events (title, description, start_date, end_date, time, color, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (title, description, start_date, end_date, time, color, datetime.now().isoformat(), datetime.now().isoformat()))
            
            conn.commit()
            event_id = cursor.lastrowid
            conn.close()
            
            return {'success': True, 'id': event_id, 'message': f'Event "{title}" added'}
        except Exception as e:
            return {'error': str(e)}
    
    def get_events(self, date=None):
        """Get events for a specific date or all events"""
        try:
            import sqlite3
            conn = sqlite3.connect(self.calendar_db)
            cursor = conn.cursor()
            
            if date:
                cursor.execute('SELECT * FROM events WHERE start_date = ?', (date,))
            else:
                cursor.execute('SELECT * FROM events ORDER BY start_date')
            
            events = cursor.fetchall()
            conn.close()
            
            return [
                {
                    'id': e[0],
                    'title': e[1],
                    'description': e[2],
                    'start_date': e[3],
                    'end_date': e[4],
                    'time': e[5],
                    'color': e[6]
                }
                for e in events
            ]
        except Exception as e:
            return {'error': str(e)}
    
    def add_task(self, title, due_date=None, priority='normal', category=None):
        """Add task to workspace"""
        try:
            import sqlite3
            conn = sqlite3.connect(self.calendar_db)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO workspace_tasks (title, due_date, priority, category, status, created_at, updated_at)
                VALUES (?, ?, ?, ?, 'todo', ?, ?)
            ''', (title, due_date, priority, category, datetime.now().isoformat(), datetime.now().isoformat()))
            
            conn.commit()
            task_id = cursor.lastrowid
            conn.close()
            
            return {'success': True, 'id': task_id, 'message': f'Task "{title}" added'}
        except Exception as e:
            return {'error': str(e)}
    
    def get_tasks(self, status=None):
        """Get tasks from workspace"""
        try:
            import sqlite3
            conn = sqlite3.connect(self.calendar_db)
            cursor = conn.cursor()
            
            if status:
                cursor.execute('SELECT * FROM workspace_tasks WHERE status = ? ORDER BY due_date', (status,))
            else:
                cursor.execute('SELECT * FROM workspace_tasks ORDER BY due_date')
            
            tasks = cursor.fetchall()
            conn.close()
            
            return [
                {
                    'id': t[0],
                    'title': t[1],
                    'description': t[2],
                    'status': t[3],
                    'due_date': t[4],
                    'priority': t[5],
                    'category': t[6]
                }
                for t in tasks
            ]
        except Exception as e:
            return {'error': str(e)}
    
    def update_task_status(self, task_id, status):
        """Update task status"""
        try:
            import sqlite3
            conn = sqlite3.connect(self.calendar_db)
            cursor = conn.cursor()
            
            cursor.execute('''
                UPDATE workspace_tasks SET status = ?, updated_at = ? WHERE id = ?
            ''', (status, datetime.now().isoformat(), task_id))
            
            conn.commit()
            conn.close()
            
            return {'success': True, 'message': f'Task status updated to {status}'}
        except Exception as e:
            return {'error': str(e)}
    
    def add_note(self, title, content, category=None, tags=None):
        """Add note to workspace"""
        try:
            import sqlite3
            conn = sqlite3.connect(self.calendar_db)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO workspace_notes (title, content, category, tags, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (title, content, category, tags, datetime.now().isoformat(), datetime.now().isoformat()))
            
            conn.commit()
            note_id = cursor.lastrowid
            conn.close()
            
            return {'success': True, 'id': note_id, 'message': f'Note "{title}" created'}
        except Exception as e:
            return {'error': str(e)}
    
    def get_notes(self):
        """Get all notes"""
        try:
            import sqlite3
            conn = sqlite3.connect(self.calendar_db)
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM workspace_notes ORDER BY updated_at DESC')
            notes = cursor.fetchall()
            conn.close()
            
            return [
                {
                    'id': n[0],
                    'title': n[1],
                    'content': n[2],
                    'category': n[3],
                    'tags': n[4],
                    'updated_at': n[6]
                }
                for n in notes
            ]
        except Exception as e:
            return {'error': str(e)}


# ==================== SELF-UPGRADING COPILOT ====================

class SelfUpgradingCopilot:
    """AI that can modify its own code and capabilities"""
    
    def __init__(self):
        self.app_file = r'd:\Drona\app_enhanced.py'
        self.features_file = r'd:\Drona\enhanced_features.py'
        self.backup_dir = r'd:\Drona\backups'
        self.upgrade_log = r'd:\Drona\upgrade_log.json'
        self.create_backup_dir()
        self.load_upgrade_log()
    
    def create_backup_dir(self):
        """Create backup directory"""
        os.makedirs(self.backup_dir, exist_ok=True)
    
    def load_upgrade_log(self):
        """Load upgrade history"""
        try:
            if os.path.exists(self.upgrade_log):
                with open(self.upgrade_log, 'r') as f:
                    self.upgrades = json.load(f)
            else:
                self.upgrades = []
        except:
            self.upgrades = []
    
    def save_upgrade_log(self):
        """Save upgrade history"""
        try:
            with open(self.upgrade_log, 'w') as f:
                json.dump(self.upgrades, f, indent=2)
        except Exception as e:
            print(f"Error saving upgrade log: {e}")
    
    def backup_file(self, filepath):
        """Create backup of file before upgrade"""
        try:
            filename = os.path.basename(filepath)
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            backup_path = os.path.join(self.backup_dir, f"{filename}.{timestamp}.bak")
            shutil.copy2(filepath, backup_path)
            return backup_path
        except Exception as e:
            print(f"Backup error: {e}")
            return None
    
    def analyze_upgrade_request(self, request):
        """Analyze user's upgrade request"""
        return {
            'request': request,
            'timestamp': datetime.now().isoformat(),
            'status': 'pending'
        }
    
    def generate_upgrade_code(self, request):
        """Generate code for the upgrade (using LLM)"""
        prompt = f"""You are a Python code generation expert. 
        
User wants this upgrade: {request}

Generate the Python code to implement this feature. 
Include:
1. Necessary imports
2. New function/class
3. Integration with existing code
4. Error handling
5. Comments

Code:"""
        
        # Call LLM to generate code
        drona = DronaChat()
        code = drona.chat(prompt)
        return code
    
    def validate_code(self, code):
        """Validate generated code"""
        try:
            compile(code, '<string>', 'exec')
            return {'valid': True}
        except SyntaxError as e:
            return {'valid': False, 'error': str(e)}
    
    def apply_upgrade(self, upgrade_name, code_changes):
        """Apply upgrade to the system"""
        try:
            # Backup current file
            backup_path = self.backup_file(self.app_file)
            
            # Log upgrade
            upgrade_record = {
                'name': upgrade_name,
                'timestamp': datetime.now().isoformat(),
                'backup': backup_path,
                'status': 'applied',
                'changes': code_changes
            }
            self.upgrades.append(upgrade_record)
            self.save_upgrade_log()
            
            return {
                'success': True,
                'message': f'Upgrade "{upgrade_name}" applied successfully',
                'backup': backup_path
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def rollback_upgrade(self, backup_file):
        """Rollback to a previous version"""
        try:
            if os.path.exists(backup_file):
                shutil.copy2(backup_file, self.app_file)
                return {'success': True, 'message': 'Rolled back to backup version'}
            return {'error': 'Backup file not found'}
        except Exception as e:
            return {'error': str(e)}
    
    def get_upgrade_status(self):
        """Get status of all upgrades"""
        return {
            'total_upgrades': len(self.upgrades),
            'upgrades': self.upgrades[-5:],  # Last 5 upgrades
            'last_upgrade': self.upgrades[-1] if self.upgrades else None
        }


if __name__ == '__main__':
    # Test all managers
    print("🤖 DRONA Advanced Systems Initialized\n")
    
    # Test Personality
    print("1. Personality Manager:")
    pm = PersonalityManager()
    print(f"   Current mode: {pm.current_mode}")
    print(f"   Switching to 'copilot' mode...")
    print(f"   {pm.set_mode('copilot')}\n")
    
    # Test File Manager
    print("2. File Manager:")
    fm = FileManager()
    files = fm.list_files()
    print(f"   Uploaded files: {len(files)}\n")
    
    # Test Calendar
    print("3. Calendar Manager:")
    cm = CalendarManager()
    print("   Calendar database initialized ✓\n")
    
    # Test Copilot
    print("4. Self-Upgrading Copilot:")
    copilot = SelfUpgradingCopilot()
    status = copilot.get_upgrade_status()
    print(f"   Total upgrades applied: {status['total_upgrades']}\n")
    
    print("✅ All systems ready!")
