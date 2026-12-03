import csv 
from pathlib import Path

total = []
totals = {}

for file in sorted(Path("branch_sales").glob("*.csv")):
    with open(file) as f:
        rows = list(csv.DictReader(f))
    for sale in rows:
        branch = sale["branch"]
        totals[branch] = totals.get(branch, 0) + float(sale["amount"])

targets = {
    "Kuala Lumpur": 5500, 
    "Penang": 4500, 
    "Johor Bahru": 5000, 
    "Ipoh": 3000, 
    "Kuching": 4000
}

for branch, total in totals.items():
    flag = ""
    if total < targets[branch]:
        flag = "BELOW TARGET"
    elif total > targets[branch]:
        flag = "ABOVE TARGET"
    elif total == targets[branch]:
        flag = "SAME TARGET"
    else:
        flag = "OK"

    print(f"{branch}: RM {total:,.2f} {flag}")

 