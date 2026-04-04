from pathlib import Path
import re
replacements = [
    (r"#FFD93D", "#4A90E2"),
    (r"#FFC107", "#357ABD"),
    (r"#FFD700", "#4A90E2"),
    (r"#FFA500", "#2E5C8A"),
    (r"#FF8C00", "#2C5AA0"),
    (r"#DC143C", "#E91E63"),
    (r"#B22222", "#D81B60"),
    (r"#8B0000", "#C2185B"),
    (r"#E53935", "#D81B60"),
    (r"rgba\(255, 215, 0,", "rgba(74, 144, 226,"),
    (r"rgba\(255, 165, 0,", "rgba(74, 144, 226,"),
    (r"rgba\(255, 105, 180,", "rgba(255, 107, 107,"),
]
for path in Path('.').glob('*.html'):
    text = path.read_text(encoding='utf-8')
    orig = text
    for old, new in replacements:
        text = re.sub(old, new, text)
    if text != orig:
        path.write_text(text, encoding='utf-8')
        print(f'updated {path}')
