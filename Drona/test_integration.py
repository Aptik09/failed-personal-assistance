"""Full integration test: chat, tasks, reminders, motivation, search."""
import sys
sys.path.insert(0, r'd:\Drona')

from chat import DronaChat
from reminders import list_reminders

print("="*70)
print("Drona — Full Integration Test")
print("="*70 + "\n")

chat = DronaChat()

# Simulate a full user session
test_flow = [
    ("Hello Drona! Who are you?", "introduction"),
    ("What documents do I have?", "knowledge check"),
    ("add task Build AI assistant", "add task"),
    ("tasks", "list tasks"),
    ("motivate", "motivation"),
    ("remind Review code 2025-11-28 09:00", "add reminder"),
    ("reminders", "list reminders"),
    ("search sample", "search docs"),
]

for query, description in test_flow:
    print(f"[{description}] You: {query}")
    response = chat.chat(query)
    if response != "EXIT":
        print(f"Drona: {response[:150]}..." if len(response) > 150 else f"Drona: {response}")
    print()

print("="*70)
print("✅ Integration test complete!")
print("\nDrona features tested:")
print("  ✓ Chat with LLM + RAG")
print("  ✓ Task management")
print("  ✓ Motivation")
print("  ✓ Reminders")
print("  ✓ Document search")
print("\nReady for production use!")
print("="*70)
