"""Drona Chat — Interactive assistant with RAG + cloud LLM.

Features:
- Chat-like interface (like ChatGPT)
- Retrieves relevant docs from local knowledge base
- Uses cloud LLM for generation (OpenRouter or similar)
- Persistent memory within session
- Can add tasks, get motivation, search docs

Usage:
  python chat.py

Set API token via environment variable:
  $env:OPENROUTER_API_KEY="your-key"
  python chat.py
"""
import os
import sys
import json
import sqlite3
import datetime
from typing import List, Dict

from drona import DATA_DIR, TaskManager, MotivationAgent
from retrieve import search as simple_search
from reminders import add_reminder, list_reminders, check_due_reminders

try:
    from embeddings import search_by_embedding
    _HAS_EMBEDDINGS = True
except Exception:
    _HAS_EMBEDDINGS = False

import requests

# LLM config
LLM_API_BASE = "https://openrouter.ai/api/v1"
LLM_MODEL = "mistralai/mistral-7b-instruct"  # Free/affordable model on OpenRouter
MEMORY_PATH = os.path.join(DATA_DIR, "chat_memory.json")


def get_api_key():
    """Get API key from env or config."""
    key = os.environ.get("OPENROUTER_API_KEY", "").strip()
    if key:
        return key
    # Try config file
    config_path = os.path.join(DATA_DIR, "config.json")
    if os.path.exists(config_path):
        try:
            with open(config_path) as f:
                cfg = json.load(f)
                key = cfg.get("openrouter_api_key", "").strip()
                if key:
                    return key
        except Exception:
            pass
    return None


def save_api_key(key: str):
    """Save API key to config file."""
    config_path = os.path.join(DATA_DIR, "config.json")
    cfg = {}
    if os.path.exists(config_path):
        try:
            with open(config_path) as f:
                cfg = json.load(f)
        except Exception:
            pass
    cfg["openrouter_api_key"] = key
    with open(config_path, 'w') as f:
        json.dump(cfg, f, indent=2)
    print("Drona: API key saved to config.json")


def load_memory() -> List[Dict]:
    """Load chat history from session."""
    if os.path.exists(MEMORY_PATH):
        try:
            with open(MEMORY_PATH) as f:
                return json.load(f)
        except Exception:
            return []
    return []


def save_memory(history: List[Dict]):
    """Save chat history."""
    with open(MEMORY_PATH, 'w') as f:
        json.dump(history, f, indent=2)


def retrieve_context(query: str, top_k: int = 2) -> str:
    """Retrieve relevant docs using embeddings or simple search."""
    context = ""
    
    # Try semantic search first
    if _HAS_EMBEDDINGS:
        try:
            results = search_by_embedding(query, top_k=top_k)
            if results:
                context = "**Retrieved documents:**\n"
                for r in results:
                    context += f"- {r['title']}: {r['text'][:200]}...\n"
                return context
        except Exception as e:
            pass
    
    # Fallback to simple keyword search
    simple_results = simple_search(query, top_k=top_k)
    if simple_results:
        context = "**Retrieved documents:**\n"
        for r in simple_results:
            context += f"- {r[1]}: {r[2][:200] if len(r) > 2 else 'N/A'}...\n"
    
    return context


def call_llm(messages: List[Dict], api_key: str) -> str:
    """Call cloud LLM (OpenRouter) for chat."""
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    
    payload = {
        "model": LLM_MODEL,
        "messages": messages,
        "temperature": 0.7,
        "max_tokens": 500,
    }
    
    try:
        resp = requests.post(f"{LLM_API_BASE}/chat/completions", json=payload, headers=headers, timeout=30)
        if resp.status_code == 200:
            data = resp.json()
            return data['choices'][0]['message']['content']
        else:
            return f"LLM Error ({resp.status_code}): {resp.text[:200]}"
    except Exception as e:
        return f"LLM request failed: {str(e)}"


class DronaChat:
    def __init__(self):
        self.tm = TaskManager()
        self.mot = MotivationAgent(self.tm)
        self.history = load_memory()
        self.api_key = get_api_key()
    
    def _system_prompt(self) -> str:
        """Drona's personality and instructions."""
        return """You are Drona, an intelligent personal assistant. You are:
- Respectful, supportive, and honest
- Helpful with advice, scheduling, motivation
- Knowledgeable about user's personal documents (if provided in context)
- Concise but thorough in responses
- Willing to help with tasks, reminders, and conversation

When given retrieved documents, use them to ground your responses in the user's data."""
    
    def chat(self, user_input: str) -> str:
        """Process user input and return response."""
        # Check for special commands
        if user_input.lower() in ('quit', 'exit', 'q'):
            return "EXIT"
        
        if user_input.lower() == "tasks":
            rows = self.tm.list_tasks()
            if not rows:
                return "Drona: No tasks. Clean slate!"
            resp = "Drona: Your tasks:\n"
            for r in rows:
                resp += f"{r[0]}) [{r[3]}] {r[1]}\n"
            return resp
        
        if user_input.lower() == "motivate":
            return "Drona: " + self.mot.daily_quote() + "\n" + self.mot.personalized_advice()
        
        if user_input.lower().startswith("add task "):
            title = user_input[9:].strip()
            tid = self.tm.add_task(title)
            return f"Drona: Task added (id={tid})."
        
        if user_input.lower().startswith("search "):
            query = user_input[7:].strip()
            results = simple_search(query, top_k=3)
            if not results:
                return "Drona: No matches found in your documents."
            resp = f"Drona: Found {len(results)} results:\n"
            for r in results:
                resp += f"- {r[1]}: {r[2][:100] if len(r) > 2 else 'N/A'}...\n"
            return resp
        
        if user_input.lower().startswith("remind "):
            # Format: "remind <title> <date> <time>" e.g., "remind Study 2025-11-26 14:30"
            parts = user_input[7:].strip().split()
            if len(parts) < 3:
                return "Drona: Format: remind <title> YYYY-MM-DD HH:MM"
            title = " ".join(parts[:-2])
            date_str = parts[-2]
            time_str = parts[-1]
            ok = add_reminder(title, date_str, time_str)
            return f"Drona: Reminder set for {title}." if ok else "Drona: Invalid reminder format."
        
        if user_input.lower() == "reminders":
            rows = list_reminders(completed=False)
            if not rows:
                return "Drona: No pending reminders."
            resp = "Drona: Your reminders:\n"
            for r in rows:
                resp += f"{r[0]}) {r[1]} at {r[2]}\n"
            return resp
        
        # Check for due reminders before each response
        due = check_due_reminders()
        if due:
            check_msg = f"\n⏰ *Alert*: {len(due)} reminder(s) due:\n"
            for rid, title, due_at in due:
                check_msg += f"  - {title}\n"
        
        # Regular chat with RAG
        if not self.api_key:
            return "Drona: API key not set. Run: $env:OPENROUTER_API_KEY='your-key'; python chat.py"
        
        # Retrieve context
        context = retrieve_context(user_input, top_k=2)
        
        # Build messages for LLM
        messages = [{'role': 'system', 'content': self._system_prompt()}]
        
        # Add recent history (last 5 messages for context)
        for msg in self.history[-10:]:
            messages.append(msg)
        
        # Add retrieved context if available
        if context:
            messages.append({'role': 'user', 'content': f"Context from my documents:\n{context}"})
        
        # Add current user message
        messages.append({'role': 'user', 'content': user_input})
        
        # Get LLM response
        response = call_llm(messages, self.api_key)
        
        # Save to memory
        self.history.append({'role': 'user', 'content': user_input})
        self.history.append({'role': 'assistant', 'content': response})
        save_memory(self.history)
        
        return f"Drona: {response}"
    
    def menu(self):
        """Interactive chat loop."""
        print("\n" + "="*60)
        print("Drona — Your Personal AI Assistant")
        print("="*60)
        print("Commands: 'tasks' | 'motivate' | 'add task <name>' | 'search <term>' | 'quit'")
        print("Or just chat naturally!\n")
        
        # Setup API key if missing
        if not self.api_key:
            print("First run setup — setting API key for cloud LLM.")
            print("Get free OpenRouter API key from https://openrouter.ai")
            key = input("Paste your OpenRouter API key (or press Enter for demo mode): ").strip()
            if key:
                self.api_key = key
                save_api_key(key)
            else:
                print("Drona: Running in demo mode (LLM unavailable). Try commands like 'tasks', 'motivate', 'search'.\n")
        
        while True:
            try:
                user_input = input("You: ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nDrona: Goodbye!")
                break
            
            if not user_input:
                continue
            
            response = self.chat(user_input)
            if response == "EXIT":
                print("Drona: Take care — come back when you're ready.")
                break
            
            print(response)
            print()


def main():
    chat = DronaChat()
    chat.menu()


if __name__ == '__main__':
    main()
