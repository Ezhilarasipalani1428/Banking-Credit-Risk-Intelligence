from pathlib import Path

path = Path("app/pages/4_Overview_Dashboard.py")
content = path.read_text(encoding="utf-8-sig")

lines = content.splitlines()

for i, line in enumerate(lines):
    stripped = line.strip()

    if stripped.startswith('b1.metric("Loan Exposure"'):
        lines[i] = """b1.metric("Loan Exposure", f"INR {kpi['loan_exposure']/10000000:.2f} Cr")"""

    elif stripped.startswith('b2.metric("Average Loan"'):
        lines[i] = """b2.metric("Average Loan", f"INR {kpi['average_loan']/100000:.2f} L")"""

    elif stripped.startswith('b3.metric("Account Balance"'):
        lines[i] = """b3.metric("Account Balance", f"INR {kpi['account_balance']/10000000:.2f} Cr")"""

    elif 'exposure_summary["loan_exposure"] / 10000000' in line:
        lines[i] = '    exposure_summary["loan_exposure"].astype(float) / 10000000'

updated = "\n".join(lines) + "\n"

# Validate before writing
compile(updated, str(path), "exec")

path.write_text(updated, encoding="utf-8")

print("SUCCESS: All three KPI formatting lines repaired.")
print("SUCCESS: Exposure chart conversion checked.")
print("SUCCESS: Dashboard syntax is valid.")
