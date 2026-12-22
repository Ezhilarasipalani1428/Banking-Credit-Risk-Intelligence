from pathlib import Path

path = Path("app/pages/4_Overview_Dashboard.py")

content = path.read_text(encoding="utf-8-sig")
content = content.replace("\ufeff", "")

path.write_text(content, encoding="utf-8")

compile(content, str(path), "exec")

print("SUCCESS: Hidden characters removed.")
print("SUCCESS: Dashboard Python syntax is valid.")
