from pathlib import Path

path = Path("app/pages/4_Overview_Dashboard.py")
content = path.read_text(encoding="utf-8-sig")

captions = [
    'st.caption(\n    "Dashboard data is retrieved directly from the banking_credit_risk MySQL database."\n)',
    'st.caption("Default rates are calculated from historical loan outcomes.")',
    'st.caption("Delinquency buckets count repayment records. Loan-type metrics use loan-level historical outcomes.")'
]

for caption in captions:
    content = content.replace(caption, "")

compile(content, str(path), "exec")
path.write_text(content, encoding="utf-8")

print("SUCCESS: Technical dashboard captions removed.")
print("SUCCESS: Dashboard syntax is valid.")
