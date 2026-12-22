from pathlib import Path

dashboard = Path("app/pages/4_Overview_Dashboard.py")
snippet_file = Path("customer_risk_section.txt")

content = dashboard.read_text(encoding="utf-8")
snippet = snippet_file.read_text(encoding="utf-8")

if "CUSTOMER RISK SEGMENTATION" in content:
    print("Customer Risk Segmentation already exists. No changes made.")
else:
    position = content.rfind("st.caption(")

    if position == -1:
        print("ERROR: Could not find the final st.caption() location.")
    else:
        updated = content[:position] + "\n\n" + snippet + "\n\n" + content[position:]
        dashboard.write_text(updated, encoding="utf-8")
        print("CUSTOMER RISK SEGMENTATION INSERTED SUCCESSFULLY")
