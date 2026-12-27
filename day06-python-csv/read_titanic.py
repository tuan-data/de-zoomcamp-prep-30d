import csv 
from pathlib import Path

csv_path = Path("../day02-linux-cli/data/titanic.csv")

total_rows = 0
first_class_cherbourg = 0
survived_count = 0

with csv_path.open(mode='r', encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        total_rows += 1
        if row["pclass"] == "1" and row["embarked"] == "C":
            first_class_cherbourg += 1
            if row["survived"] == "1":
                survived_count += 1

print(f"Tổng số hành khách: {total_rows}")
print(f"Hạng 1 & lên tàu ở Cherbourg: {first_class_cherbourg}")
print(f"Trong số đó sống sót: {survived_count}")
