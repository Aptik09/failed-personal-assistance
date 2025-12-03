/* Drona - Frontend JavaScript */

class DronaUI {
    constructor() {
        this.currentView = 'chat';
        this.voiceEnabled = true;
        this.messages = [];
        this.tasks = [];
        this.reminders = [];
        
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.loadTasks();
        this.loadReminders();
        this.loadMotivation();
    }

    setupEventListeners() {
        // Navigation
        document.querySelectorAll('.nav-btn').forEach(btn => {
            btn.addEventListener('click', (e) => this.switchView(e.target.dataset.view));
        });

        // Chat
        document.getElementById('send-btn').addEventListener('click', () => this.sendMessage());
        document.getElementById('chat-input').addEventListener('keypress', (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                this.sendMessage();
            }
        });
        document.getElementById('voice-input-btn').addEventListener('click', () => this.listenForVoice());

        // Tasks
        document.getElementById('add-task-btn').addEventListener('click', () => this.addTask());
        document.getElementById('task-title').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.addTask();
        });

        // Reminders
        document.getElementById('add-reminder-btn').addEventListener('click', () => this.addReminder());

        // Motivation
        document.getElementById('refresh-motivation-btn').addEventListener('click', () => this.loadMotivation());

        // Search
        document.getElementById('search-input').addEventListener('input', (e) => this.search(e.target.value));
        document.querySelectorAll('.search-tab').forEach(tab => {
            tab.addEventListener('click', (e) => {
                document.querySelectorAll('.search-tab').forEach(t => t.classList.remove('active'));
                e.target.classList.add('active');
            });
        });

        // Settings
        document.getElementById('settings-btn').addEventListener('click', () => this.openSettings());
        document.getElementById('voice-toggle').addEventListener('click', () => this.toggleVoice());
        document.querySelector('.close-btn').addEventListener('click', () => this.closeSettings());
        document.getElementById('voice-speed').addEventListener('input', (e) => {
            document.getElementById('voice-speed-display').textContent = e.target.value + ' wpm';
            this.setVoiceSpeed(parseInt(e.target.value));
        });
        document.getElementById('voice-volume').addEventListener('input', (e) => {
            document.getElementById('voice-volume-display').textContent = e.target.value + '%';
            this.setVoiceVolume(parseInt(e.target.value));
        });
        document.getElementById('export-data-btn').addEventListener('click', () => this.exportData());
        document.getElementById('clear-history-btn').addEventListener('click', () => this.clearHistory());

        // Settings modal click outside
        document.getElementById('settings-modal').addEventListener('click', (e) => {
            if (e.target.id === 'settings-modal') {
                this.closeSettings();
            }
        });

        // Dark mode toggle
        document.getElementById('dark-mode').addEventListener('change', (e) => {
            document.body.style.filter = e.target.checked ? 'none' : 'invert(1) hue-rotate(180deg)';
        });
    }

    switchView(viewName) {
        this.currentView = viewName;
        
        // Update nav buttons
        document.querySelectorAll('.nav-btn').forEach(btn => {
            btn.classList.toggle('active', btn.dataset.view === viewName);
        });

        // Update view containers
        document.querySelectorAll('.view-container').forEach(view => {
            view.classList.toggle('active', view.dataset.view === viewName);
        });

        // Scroll to top
        document.querySelector('.main-content').scrollTop = 0;
    }

    async sendMessage() {
        const input = document.getElementById('chat-input');
        const message = input.value.trim();
        
        if (!message) return;

        // Add user message
        this.addMessageToChat('user', message);
        input.value = '';

        // Show loading spinner
        this.showSpinner(true);

        try {
            const response = await fetch('/api/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ message })
            });

            const data = await response.json();
            const assistantMessage = data.response || 'I encountered an error processing your request.';

            // Add assistant response
            this.addMessageToChat('assistant', assistantMessage);

            // Speak response if voice enabled
            if (this.voiceEnabled && data.speak) {
                this.playVoiceResponse(data.speak);
            }
        } catch (error) {
            console.error('Chat error:', error);
            this.addMessageToChat('assistant', '❌ Error connecting to server. Please try again.');
        } finally {
            this.showSpinner(false);
        }
    }

    addMessageToChat(role, message) {
        const messagesDiv = document.getElementById('chat-messages');
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${role}`;
        
        const content = document.createElement('div');
        content.className = 'message-content';
        content.innerHTML = this.formatMessage(message);
        
        messageDiv.appendChild(content);
        messagesDiv.appendChild(messageDiv);
        
        // Scroll to bottom
        messagesDiv.scrollTop = messagesDiv.scrollHeight;
    }

    formatMessage(text) {
        // Convert markdown-like formatting to HTML
        let html = text
            .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
            .replace(/_(.*?)_/g, '<em>$1</em>')
            .replace(/`(.*?)`/g, '<code>$1</code>')
            .replace(/\n/g, '<br>');
        
        return html;
    }

    playVoiceResponse(text) {
        // Create audio from text-to-speech
        const utterance = new SpeechSynthesisUtterance(text);
        utterance.rate = 1.0;
        utterance.pitch = 1.0;
        utterance.volume = 1.0;
        
        if (typeof speechSynthesis !== 'undefined') {
            speechSynthesis.speak(utterance);
        }
    }

    async listenForVoice() {
        if (!('webkitSpeechRecognition' in window) && !('SpeechRecognition' in window)) {
            alert('Speech recognition not supported in this browser');
            return;
        }

        const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
        const recognition = new SpeechRecognition();
        
        recognition.continuous = false;
        recognition.interimResults = false;
        recognition.language = 'en-US';

        const btn = document.getElementById('voice-input-btn');
        btn.textContent = '🎤 Listening...';
        btn.style.background = 'rgba(0, 217, 255, 0.3)';

        recognition.onresult = (event) => {
            const transcript = event.results[0][0].transcript;
            document.getElementById('chat-input').value = transcript;
            btn.textContent = '🎤';
            btn.style.background = '';
        };

        recognition.onerror = (event) => {
            console.error('Speech error:', event.error);
            btn.textContent = '🎤';
            btn.style.background = '';
        };

        recognition.onend = () => {
            btn.textContent = '🎤';
            btn.style.background = '';
        };

        recognition.start();
    }

    toggleVoice() {
        this.voiceEnabled = !this.voiceEnabled;
        const btn = document.getElementById('voice-toggle');
        btn.textContent = this.voiceEnabled ? '🔊 Voice: ON' : '🔇 Voice: OFF';
    }

    async addTask() {
        const title = document.getElementById('task-title').value.trim();
        const details = document.getElementById('task-details').value.trim();

        if (!title) return;

        this.showSpinner(true);

        try {
            const response = await fetch('/api/tasks', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ title, details })
            });

            if (response.ok) {
                document.getElementById('task-title').value = '';
                document.getElementById('task-details').value = '';
                this.loadTasks();
            }
        } catch (error) {
            console.error('Task error:', error);
        } finally {
            this.showSpinner(false);
        }
    }

    async loadTasks() {
        try {
            const response = await fetch('/api/tasks');
            const data = await response.json();
            this.tasks = data.tasks || [];

            const taskList = document.getElementById('task-list');
            taskList.innerHTML = '';

            if (this.tasks.length === 0) {
                taskList.innerHTML = '<p class="loading">No tasks yet. Add one to get started!</p>';
                return;
            }

            this.tasks.forEach(task => {
                const taskDiv = document.createElement('div');
                taskDiv.className = 'task-item';
                taskDiv.innerHTML = `
                    <div class="task-content">
                        <div class="task-title">${task.title}</div>
                        <div class="task-details">${task.details || 'No details'}</div>
                    </div>
                    <div class="task-actions">
                        <button class="task-btn ${task.status === 'completed' ? 'complete' : ''}" 
                                onclick="window.dronaUI.completeTask('${task.id}')">
                            ${task.status === 'completed' ? '✓' : '○'}
                        </button>
                        <button class="task-btn" onclick="window.dronaUI.deleteTask('${task.id}')">
                            🗑️
                        </button>
                    </div>
                `;
                taskList.appendChild(taskDiv);
            });
        } catch (error) {
            console.error('Load tasks error:', error);
        }
    }

    async completeTask(taskId) {
        try {
            await fetch(`/api/tasks/${taskId}`, {
                method: 'PUT',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ status: 'completed' })
            });
            this.loadTasks();
        } catch (error) {
            console.error('Complete task error:', error);
        }
    }

    async deleteTask(taskId) {
        if (!confirm('Delete this task?')) return;

        try {
            await fetch(`/api/tasks/${taskId}`, { method: 'DELETE' });
            this.loadTasks();
        } catch (error) {
            console.error('Delete task error:', error);
        }
    }

    async addReminder() {
        const title = document.getElementById('reminder-title').value.trim();
        const dueAt = document.getElementById('reminder-time').value;

        if (!title || !dueAt) {
            alert('Please enter title and time');
            return;
        }

        this.showSpinner(true);

        try {
            const response = await fetch('/api/reminders', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ title, due_at: dueAt })
            });

            if (response.ok) {
                document.getElementById('reminder-title').value = '';
                document.getElementById('reminder-time').value = '';
                this.loadReminders();
            }
        } catch (error) {
            console.error('Reminder error:', error);
        } finally {
            this.showSpinner(false);
        }
    }

    async loadReminders() {
        try {
            const response = await fetch('/api/reminders');
            const data = await response.json();
            this.reminders = data.reminders || [];

            const reminderList = document.getElementById('reminder-list');
            reminderList.innerHTML = '';

            if (this.reminders.length === 0) {
                reminderList.innerHTML = '<p class="loading">No reminders yet. Add one to stay organized!</p>';
                return;
            }

            this.reminders.forEach(reminder => {
                const dueDate = new Date(reminder.due_at).toLocaleString();
                const reminderDiv = document.createElement('div');
                reminderDiv.className = 'reminder-item';
                reminderDiv.innerHTML = `
                    <div class="reminder-content">
                        <div class="reminder-title">${reminder.title}</div>
                        <div class="reminder-time">⏰ ${dueDate}</div>
                    </div>
                    <div class="reminder-actions">
                        <button class="reminder-btn" onclick="window.dronaUI.deleteReminder('${reminder.id}')">
                            🗑️
                        </button>
                    </div>
                `;
                reminderList.appendChild(reminderDiv);
            });
        } catch (error) {
            console.error('Load reminders error:', error);
        }
    }

    async deleteReminder(reminderId) {
        try {
            await fetch(`/api/reminders/${reminderId}`, { method: 'DELETE' });
            this.loadReminders();
        } catch (error) {
            console.error('Delete reminder error:', error);
        }
    }

    async search(query) {
        if (!query.trim()) {
            document.getElementById('search-results').innerHTML = '<p class="hint">Start typing to search...</p>';
            return;
        }

        const searchType = document.querySelector('.search-tab.active').dataset.type;

        try {
            const response = await fetch('/api/search', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ query, search_type: searchType })
            });

            const data = await response.json();
            const results = data.results || [];

            const resultsDiv = document.getElementById('search-results');
            resultsDiv.innerHTML = '';

            if (results.length === 0) {
                resultsDiv.innerHTML = '<p class="loading">No results found</p>';
                return;
            }

            results.forEach(result => {
                const resultDiv = document.createElement('div');
                resultDiv.className = 'search-result';
                resultDiv.innerHTML = `
                    <div class="result-title">${result.title || 'Untitled'}</div>
                    <div class="result-preview">${result.preview || result.content}</div>
                `;
                resultsDiv.appendChild(resultDiv);
            });
        } catch (error) {
            console.error('Search error:', error);
        }
    }

    async loadMotivation() {
        this.showSpinner(true);

        try {
            const response = await fetch('/api/motivation');
            const data = await response.json();

            const container = document.getElementById('motivation-container');
            container.innerHTML = `
                <div class="motivation-content">
                    <div class="motivation-quote">"${data.quote}"</div>
                    <div class="motivation-advice">${data.advice}</div>
                </div>
            `;
        } catch (error) {
            console.error('Motivation error:', error);
            document.getElementById('motivation-container').innerHTML = 
                '<p class="loading">Could not load motivation. Try again!</p>';
        } finally {
            this.showSpinner(false);
        }
    }

    openSettings() {
        document.getElementById('settings-modal').classList.add('active');
    }

    closeSettings() {
        document.getElementById('settings-modal').classList.remove('active');
    }

    setVoiceSpeed(wpm) {
        // Send to server
        fetch('/api/settings', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ voice_speed: wpm })
        }).catch(err => console.error('Settings error:', err));
    }

    setVoiceVolume(volume) {
        // Send to server
        fetch('/api/settings', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ voice_volume: volume })
        }).catch(err => console.error('Settings error:', err));
    }

    exportData() {
        const data = {
            messages: this.messages,
            tasks: this.tasks,
            reminders: this.reminders,
            exported_at: new Date().toISOString()
        };

        const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `drona-export-${Date.now()}.json`;
        a.click();
        URL.revokeObjectURL(url);
    }

    clearHistory() {
        if (!confirm('Clear all chat history? This cannot be undone.')) return;

        fetch('/api/clear-history', { method: 'POST' })
            .then(() => {
                document.getElementById('chat-messages').innerHTML = 
                    '<div class="message assistant"><div class="message-content">Chat history cleared!</div></div>';
            })
            .catch(err => console.error('Clear history error:', err));
    }

    showSpinner(show) {
        document.getElementById('spinner').classList.toggle('show', show);
    }
}

// Initialize UI when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    window.dronaUI = new DronaUI();
});
