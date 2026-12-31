import csv
from pathlib import Path


def month_name(num):
    months = {
        1: "January", 2: "February", 3: "March", 4: "April",
        5: "May", 6: "June", 7: "July", 8: "August",
        9: "September", 10: "October", 11: "November", 12: "December",
    }
    return months[num]


def clean_amount(text):
    text = text.replace("RM", "").replace(",", "")
    return float(text.strip())


def size_label(amount):
    if amount >= 1000:
        return "High"
    elif amount >= 300:
        return "Medium"
    else:
        return "Low"


folder = Path("branch_sales")
totals = {}
skipped = 0
high_count = 0

for path in sorted(folder.glob("sales_*.csv")):
    with open(path, encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)
        line_num = 2
        for parts in reader:
            branch = parts[1].strip()
            raw = parts[2].strip()
            try:
                amount = clean_amount(raw)
                totals[branch] = totals.get(branch, 0) + amount
                if size_label(amount) == "High":
                    high_count += 1
            except ValueError:
                print(f"Skipped {path.name} line {line_num}: '{raw}'")
                skipped += 1
            line_num += 1

print(f"Sales report for {month_name(10)}")
for branch in sorted(totals):
    print(f"{branch}: RM {totals[branch]:,.2f}")
print(f"Rows skipped: {skipped}")
print(f"High sales (RM 1,000 or more): {high_count}")
