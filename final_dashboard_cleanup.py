from pathlib import Path

path = Path("app/pages/4_Overview_Dashboard.py")
content = path.read_text(encoding="utf-8-sig")

content = content.replace(
    '    "Delinquency buckets count repayment records. Loan-type metrics use loan-level historical outcomes."\n',
    ''
)

compile(content, str(path), "exec")
path.write_text(content, encoding="utf-8")

print("SUCCESS: Remaining technical caption removed.")
print("SUCCESS: Dashboard syntax is valid.")
