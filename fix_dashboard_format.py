from pathlib import Path

path = Path("app/pages/4_Overview_Dashboard.py")
content = path.read_text(encoding="utf-8-sig")

# Fix chart numeric data type
content = content.replace(
    'exposure_summary["loan_exposure"] / 10000000',
    'exposure_summary["loan_exposure"].astype(float) / 10000000',
    1
)

# Fix currency labels
content = content.replace('"?{kpi[', '"INR {')

# Validate before saving
compile(content, str(path), "exec")

path.write_text(content, encoding="utf-8")

print("SUCCESS: Exposure chart formatting fixed.")
print("SUCCESS: Currency labels changed to INR.")
print("SUCCESS: Dashboard syntax is valid.")
