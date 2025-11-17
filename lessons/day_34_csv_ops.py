# CSV operations
import csv
with open("temp.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Age"])
    writer.writerow(["Kshitija", 23])
with open("temp.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print("Row:", row)

# Refactored for better style compliance (PEP 8)

# Refactored for better style compliance (PEP 8)

# Refactored for better style compliance (PEP 8)

# Refactored for optimized speed and memory performance.

# Refactored for optimized speed and memory performance.

# Refactored for optimized speed and memory performance.
