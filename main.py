"""Entry for make.fun: The Monday Morning Commit Message. Writes the entry to /output/entry.txt."""
import os
ENTRY = "fix(monday): the build passed on Friday, failed on Monday, and the only thing that changed was the calendar's attitude."
os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as fh:
    fh.write(ENTRY)
print('wrote', len(ENTRY), 'characters')
