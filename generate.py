import csv
import random
from datetime import date, timedelta

# Reproducible practice data. Each order contains one product.
rng = random.Random(42)
products = {
    "Headphones": (1500, .17), "Backpacks": (1300, .05),
    "Keyboards": (1100, .06), "Bottles": (500, .04),
    "Speakers": (1800, .09)
}
rows = []
for i in range(1, 1001):
    day = date(2026, 1, 1) + timedelta(days=rng.randrange(181))
    product = rng.choice(list(products))
    price, chance = products[product]
    status = "Returned" if rng.random() < chance else "Kept"
    rows.append([i, day, product, rng.choice([1, 1, 1, 2]), price, status])

# Simulate an export with repeated rows and inconsistent spacing.
rows[5][2] += " "
rows.extend(rows[:6])
with open("orders.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["order_id", "date", "product", "qty", "price", "status"])
    writer.writerows(rows)
