"""Quick demo of Drona chat with a simulated conversation."""
import sys
import os

# Simulate chat without needing API key
sys.path.insert(0, r'd:\Drona')
from chat import DronaChat

demo_chat = DronaChat()

print("="*60)
print("Drona Chat Demo (No API Key Required)")
print("="*60 + "\n")

# Demo commands
demo_inputs = [
    "tasks",
    "add task Review Python docs",
    "tasks",
    "motivate",
    "search unittest-term",
]

for inp in demo_inputs:
    print(f"You: {inp}")
    response = demo_chat.chat(inp)
    if response != "EXIT":
        print(response)
    print()

print("Demo complete. To run interactive chat:")
print("  $env:OPENROUTER_API_KEY='your-key'")
print("  python d:\\Drona\\chat.py")
