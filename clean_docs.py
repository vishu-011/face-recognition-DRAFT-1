import os
import re

def clean_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Pattern to match the AI docstrings:
    # """
    # Presence AI — ...
    # =================...
    # ...
    # """
    pattern = r'\"\"\"\nPresence AI —.*?\n=+.*?\n.*?\n\"\"\"\n'
    
    # We will replace it with just the last sentence of the docstring if possible,
    # or a generic docstring.
    def replacer(match):
        text = match.group(0)
        lines = text.strip().split('\n')
        # The last line before """ is usually the description
        desc = lines[-2].strip() if len(lines) > 3 else "Module."
        return f'"""{desc}"""\n'

    new_content = re.sub(pattern, replacer, content, flags=re.DOTALL)
    
    if new_content != content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Cleaned {filepath}")

for root, _, files in os.walk('.'):
    if 'venv' in root or '.git' in root or '__pycache__' in root:
        continue
    for file in files:
        if file.endswith('.py'):
            clean_file(os.path.join(root, file))
