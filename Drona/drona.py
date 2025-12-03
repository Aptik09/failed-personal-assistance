("""Drona - Offline Intelligent Agent AI Assistant
Modular, local-first assistant stored under D:\\Drona

Features:
- Initializes local directory and SQLite database
- Task manager (add/list/delete tasks)
- Knowledge base reader (search text and PDF files)
- Motivation agent (daily quote + advice based on tasks)
- Simple command-line interface

Run: `python d:\\Drona\\drona.py`
""")
import os
import sqlite3
import sys
import re
import datetime
import random
from typing import List, Tuple

try:
	import PyPDF2
	_HAS_PYPDF2 = True
except Exception:
	_HAS_PYPDF2 = False


DATA_DIR = os.path.abspath(r"D:\\Drona")
DB_PATH = os.path.join(DATA_DIR, "drona.db")


def ensure_data_dir() -> None:
	"""Ensure the main data directory and database exist."""
	if not os.path.exists(DATA_DIR):
		os.makedirs(DATA_DIR, exist_ok=True)
	# SQLite file will be created by TaskManager when connecting


class TaskManager:
	"""Manage tasks stored in a local SQLite database.

	Table schema: tasks(id INTEGER PRIMARY KEY, title TEXT, details TEXT,
	status TEXT, created_at TEXT)
	"""

	def __init__(self, db_path: str = DB_PATH):
		self.db_path = db_path
		self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
		self._create_table()

	def _create_table(self) -> None:
		cur = self.conn.cursor()
		cur.execute(
			"""
			CREATE TABLE IF NOT EXISTS tasks (
				id INTEGER PRIMARY KEY AUTOINCREMENT,
				title TEXT NOT NULL,
				details TEXT,
				status TEXT DEFAULT 'todo',
				created_at TEXT
			)
			"""
		)
		self.conn.commit()

	def add_task(self, title: str, details: str = "") -> int:
		cur = self.conn.cursor()
		created_at = datetime.datetime.utcnow().isoformat()
		cur.execute(
			"INSERT INTO tasks (title, details, created_at) VALUES (?, ?, ?)",
			(title.strip(), details.strip(), created_at),
		)
		self.conn.commit()
		task_id = cur.lastrowid
		return task_id

	def list_tasks(self, status: str = None) -> List[Tuple]:
		cur = self.conn.cursor()
		if status:
			cur.execute("SELECT id, title, details, status, created_at FROM tasks WHERE status=? ORDER BY id", (status,))
		else:
			cur.execute("SELECT id, title, details, status, created_at FROM tasks ORDER BY id")
		return cur.fetchall()

	def delete_task(self, task_id: int) -> bool:
		cur = self.conn.cursor()
		cur.execute("DELETE FROM tasks WHERE id=?", (task_id,))
		self.conn.commit()
		return cur.rowcount > 0

	def count_pending(self) -> int:
		cur = self.conn.cursor()
		cur.execute("SELECT COUNT(*) FROM tasks WHERE status!='done'")
		return cur.fetchone()[0]


class KnowledgeBaseReader:
	"""Search local text files and PDFs under the data directory."""

	def __init__(self, root_dir: str = DATA_DIR):
		self.root_dir = root_dir

	def _iter_files(self):
		for dirpath, _, filenames in os.walk(self.root_dir):
			for fn in filenames:
				yield os.path.join(dirpath, fn)

	def search_text_files(self, query: str) -> List[Tuple[str, str]]:
		"""Search plain text files (txt, md, csv, log) and return list of (path, snippet)."""
		results = []
		pattern = re.compile(re.escape(query), re.IGNORECASE)
		text_ext = {".txt", ".md", ".csv", ".log"}
		for path in self._iter_files():
			_, ext = os.path.splitext(path)
			if ext.lower() in text_ext:
				try:
					with open(path, "r", encoding="utf-8", errors="ignore") as f:
						content = f.read()
				except Exception:
					continue
				m = pattern.search(content)
				if m:
					start = max(0, m.start() - 40)
					end = min(len(content), m.end() + 40)
					snippet = content[start:end].replace("\n", " ")
					results.append((path, snippet))
		return results

	def search_pdfs(self, query: str) -> List[Tuple[str, str]]:
		"""Search inside PDFs using PyPDF2; returns (path, snippet)."""
		if not _HAS_PYPDF2:
			return [("", "PyPDF2 not installed. Install via requirements.txt")] 
		results = []
		pattern = re.compile(re.escape(query), re.IGNORECASE)
		for path in self._iter_files():
			_, ext = os.path.splitext(path)
			if ext.lower() == ".pdf":
				try:
					reader = PyPDF2.PdfReader(path)
					text_accum = []
					for page in reader.pages:
						try:
							txt = page.extract_text() or ""
						except Exception:
							txt = ""
						text_accum.append(txt)
					full = "\n".join(text_accum)
				except Exception:
					continue
				m = pattern.search(full)
				if m:
					start = max(0, m.start() - 80)
					end = min(len(full), m.end() + 80)
					snippet = full[start:end].replace("\n", " ")
					results.append((path, snippet))
		return results

	def search(self, query: str) -> List[Tuple[str, str]]:
		results = []
		results.extend(self.search_text_files(query))
		results.extend(self.search_pdfs(query))
		return results


class MotivationAgent:
	"""Provide daily quotes and personalized advice based on tasks."""

	QUOTES = [
		"Progress, not perfection.",
		"Small steps every day lead to big changes.",
		"Focus on what you can control.",
		"Break tasks into the smallest next action.",
		"Consistency compounds over time.",
	]

	def __init__(self, task_manager: TaskManager):
		self.tm = task_manager

	def daily_quote(self) -> str:
		# Deterministic for the day
		idx = datetime.date.today().toordinal() % len(self.QUOTES)
		return self.QUOTES[idx]

	def personalized_advice(self) -> str:
		pending = self.tm.count_pending()
		if pending == 0:
			return "You're all clear. Great job staying on top of things!"
		if pending <= 3:
			return f"You have {pending} pending task(s). Prioritize the top one and take a 25-minute focused session."
		if pending <= 8:
			return f"You have {pending} pending tasks. Try grouping by theme and finish one batch today."
		return f"You have {pending} pending tasks. Pick the 3 most impactful tasks and remove or delegate the rest."

	def motivate(self) -> str:
		quote = self.daily_quote()
		advice = self.personalized_advice()
		return f"Quote: {quote}\nAdvice: {advice}"


class DronaCLI:
	"""Command-line interface orchestrating modules."""

	def __init__(self):
		ensure_data_dir()
		self.tm = TaskManager()
		self.kb = KnowledgeBaseReader()
		self.mot = MotivationAgent(self.tm)

	def _prompt(self, msg: str) -> str:
		try:
			return input(msg)
		except (EOFError, KeyboardInterrupt):
			print()
			return "quit"

	def menu(self) -> None:
		print("\nDrona — your offline mentor and assistant\n")
		while True:
			print("Choose an option:")
			print("1) Add task")
			print("2) List tasks")
			print("3) Delete task")
			print("4) Search notes/PDFs")
			print("5) Get motivation")
			print("6) Exit")
			choice = self._prompt("> ").strip()
			if choice in ("6", "exit", "quit", "q"):
				print("Drona: Take care — come back when you're ready.")
				break
			if choice == "1":
				self._add_task()
			elif choice == "2":
				self._list_tasks()
			elif choice == "3":
				self._delete_task()
			elif choice == "4":
				self._search()
			elif choice == "5":
				self._motivate()
			else:
				print("Drona: Sorry, I didn't understand that. Choose a number 1-6.")

	def _add_task(self) -> None:
		title = self._prompt("Task title: ").strip()
		if not title:
			print("Drona: Title cannot be empty.")
			return
		details = self._prompt("Details (optional): ")
		tid = self.tm.add_task(title, details)
		print(f"Drona: Task added (id={tid}). Keep going — small steps work.")

	def _list_tasks(self) -> None:
		rows = self.tm.list_tasks()
		if not rows:
			print("Drona: No tasks found. Add one to get started.")
			return
		print("\nTasks:")
		for r in rows:
			tid, title, details, status, created = r
			short = (details[:60] + "...") if details and len(details) > 60 else (details or "")
			print(f"{tid}) [{status}] {title} - {short}")
		print("")

	def _delete_task(self) -> None:
		id_str = self._prompt("Task id to delete: ").strip()
		if not id_str.isdigit():
			print("Drona: Please enter a numeric id.")
			return
		ok = self.tm.delete_task(int(id_str))
		if ok:
			print("Drona: Task deleted.")
		else:
			print("Drona: Task not found.")

	def _search(self) -> None:
		query = self._prompt("Search query: ").strip()
		if not query:
			print("Drona: Give me a word or phrase to search for.")
			return
		results = self.kb.search(query)
		if not results:
			print("Drona: No matches found in your files.")
			return
		print(f"Drona: Found {len(results)} result(s):")
		for path, snippet in results:
			print(f"- {path}: ...{snippet}...")

	def _motivate(self) -> None:
		print("Drona: " + self.mot.daily_quote())
		print(self.mot.personalized_advice())


def main():
	cli = DronaCLI()
	cli.menu()


if __name__ == "__main__":
	main()

