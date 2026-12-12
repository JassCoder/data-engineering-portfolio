# * task 1

# import csv

# with open("orders.csv") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         print(row["order_id"],row["area_id"],row["distance_km"],row["earnings_pln"])

# * task 2

# import csv
# from pathlib import Path
# from datetime import datetime

# BASE = Path(__file__).parent


# def check_row(row):
#     """Return None , if the row is good, otherwise the reason it is bad."""
#     required = [
#         "order_id",
#         "date",
#         "pickup_time",
#         "dropoff_time",
#         "area_id",
#         "distance_km",
#         "earnings_pln",
#     ]
#     for column in required:
#         if row[column].strip() == "":
#             return f"missing {column}"
#     if float(row["distance_km"]) <= 0:
#         return "distance must be positive"
#     pickup = datetime.strptime(row["pickup_time"], "%H:%M")
#     dropoff = datetime.strptime(row["dropoff_time"], "%H:%M")

#     if dropoff <= pickup:
#         return "dropoff before pickup"

#     return None


# clean = []
# rejected = []

# with open(BASE / "orders.csv") as file:
#     for row in csv.DictReader(file):
#         reason = check_row(row)
#         if reason is None:
#             clean.append(row)
#         else:
#             rejected.append((row["order_id"], reason))

# print(
#     f"{len(clean) + len(rejected)} rows read, {len(clean)} kept, {len(rejected)} rejected"
# )
# for order_id, reason in rejected:
#     print(f"  order {order_id}: {reason}")


# * task 3

import csv
import sqlite3
from pathlib import Path
from datetime import datetime

BASE = Path(__file__).parent


def check_row(row):
    """Return None , if the row is good, otherwise the reason it is bad."""
    required = [
        "order_id",
        "date",
        "pickup_time",
        "dropoff_time",
        "area_id",
        "distance_km",
        "earnings_pln",
    ]
    for column in required:
        if row[column].strip() == "":
            return f"missing {column}"
    if float(row["distance_km"]) <= 0:
        return "distance must be positive"
    pickup = datetime.strptime(row["pickup_time"], "%H:%M")
    dropoff = datetime.strptime(row["dropoff_time"], "%H:%M")

    if dropoff <= pickup:
        return "dropoff before pickup"

    return None


clean = []
rejected = []

with open(BASE / "orders.csv") as file:
    for row in csv.DictReader(file):
        reason = check_row(row)
        if reason is None:
            clean.append(row)
        else:
            rejected.append((row["order_id"], reason))

print(
    f"{len(clean) + len(rejected)} rows read, {len(clean)} kept, {len(rejected)} rejected"
)
for order_id, reason in rejected:
    print(f"  order {order_id}: {reason}")

conn = sqlite3.connect(BASE / "deliveries.db")
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS orders")
cur.execute("DROP TABLE IF EXISTS areas")

cur.execute("""
CREATE TABLE areas (
    area_id   INTEGER PRIMARY KEY,
    area_name TEXT NOT NULL
)
""")
cur.execute("""
CREATE TABLE orders (
    order_id     INTEGER PRIMARY KEY,
    date         TEXT,
    pickup_time  TEXT,
    dropoff_time TEXT,
    area_id      INTEGER REFERENCES areas(area_id),
    distance_km  REAL,
    earnings_pln REAL
)
""")

with open(BASE / "areas.csv") as file:
    for row in csv.DictReader(file):
        cur.execute(
            "INSERT INTO areas VALUES (?,?)", (row["area_id"], row["area_name"])
        )

for row in clean:
    cur.execute(
        "INSERT INTO orders VALUES (?, ?, ?, ?, ?, ?, ?)",
        (
            row["order_id"],
            row["date"],
            row["pickup_time"],
            row["dropoff_time"],
            row["area_id"],
            row["distance_km"],
            row["earnings_pln"],
        ),
    )

conn.commit()

count = cur.execute("SELECT COUNT(*) FROM orders").fetchone()[0]
print(f"{count} orders saved to deliveries.db")
conn.close()
