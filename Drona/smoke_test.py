import os
import sys
from drona import TaskManager, KnowledgeBaseReader, MotivationAgent, ensure_data_dir, DATA_DIR

ensure_data_dir()
print('DATA_DIR:', DATA_DIR)

# Task manager smoke tests
tm = TaskManager()
# clean tasks for a deterministic test
try:
    tm.conn.execute('DELETE FROM tasks')
    tm.conn.commit()
except Exception as e:
    print('WARN: could not clear tasks table', e)

tid = tm.add_task('Test task', 'details for smoke test')
print('ADD:', tid)
rows = tm.list_tasks()
print('LIST COUNT:', len(rows))
for r in rows:
    print('ROW:', r)

# Create a sample text file to search
sample_path = os.path.join(DATA_DIR, 'sample_note.txt')
with open(sample_path, 'w', encoding='utf-8') as f:
    f.write('This is a sample note for unittest-term search.')

kb = KnowledgeBaseReader()
res = kb.search('unittest-term')
print('SEARCH RESULTS:', len(res))
for p, sn in res:
    print('MATCH:', p, sn[:200])

# Motivation
mot = MotivationAgent(tm)
print('MOTIVATION QUOTE:', mot.daily_quote())
print('PERSONALIZED ADVICE:', mot.personalized_advice())

# Delete the task
ok = tm.delete_task(tid)
print('DELETE OK:', ok)

sys.exit(0)
