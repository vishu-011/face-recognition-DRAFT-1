import os
import re

def refactor_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        lines = f.read().splitlines()

    out_lines = []
    indent_add = 0
    modified = False

    for line in lines:
        stripped = line.strip()
        
        if "from frontend.components.layout import" in line and "card_open" in line:
            line = line.replace("card_open, card_close", "ui_card")
            line = line.replace("card_open", "ui_card") # fallback
            line = line.replace("card_close, ", "")
            out_lines.append(line)
            modified = True
            continue
            
        if stripped.startswith("st.markdown('<div class=\"pai-camera-feed\">'"):
            # just delete
            modified = True
            continue
            
        if stripped == "st.markdown('</div>', unsafe_allow_html=True)":
            if indent_add > 0:
                # Wait, this might be a stray card_close or camera close. 
                # Let's just delete the line if it was used to close camera feed.
                pass
            modified = True
            continue

        if stripped.startswith("card_open("):
            indent = len(line) - len(line.lstrip())
            args = stripped[len("card_open("):-1]
            out_lines.append(" " * indent + f"with ui_card({args}):")
            indent_add += 4
            modified = True
            continue
            
        if stripped == "card_close()":
            indent_add -= 4
            modified = True
            continue

        out_lines.append(" " * indent_add + line)

    if modified:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write("\n".join(out_lines) + "\n")
        print(f"Refactored {filepath}")

for root, _, files in os.walk("frontend/pages"):
    for file in files:
        if file.endswith(".py"):
            refactor_file(os.path.join(root, file))
