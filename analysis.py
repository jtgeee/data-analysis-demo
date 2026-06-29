import sqlite3

# =====================
# 1. DATA SET
# =====================

raw_data = [
    ("Electronics", "300"),
    ("electronics", "300"),
    ("  Electronics  ", "150"),
    ("Clothing", "50"),
    ("CLOTHING", "60"),
    ("Clothing", "  70  "),
    ("Food", "15"),
    ("Food", "test"),         # invalid value
    ("Food", "10"),
    ("Food", None),           # missing value
    ("Furniture", "500"),
    ("Furniture", "1200"),
    ("Electronics", "300"),   # duplicate
    ("electronics", "300"),   # duplicate with casing issue
    ("Clothing", "50"),       # duplicate
]

# =====================
# 2. CLEANING THE DATA
# =====================

cleaned_data = []
seen = set()

for category, value in raw_data:
    # Check missing values
    if category is None or value is None:
        continue

    # Remove extra whitespaces and normalize casing of the text
    category = category.strip().title()

    # Convert numeric text to float, skip invalid values
    try:
        value = float(str(value).strip())
    except ValueError:
        continue

    # Remove duplicates
    record = (category, value)
    if record in seen:
        continue
    seen.add(record)

    cleaned_data.append(record)

# =====================
# CLEANING SUMMARY
# =====================

raw_count = len(raw_data)
cleaned_count = len(cleaned_data)
removed = raw_count - cleaned_count

print("=== CLEANING SUMMARY ===")
print(f"Raw row count:     {raw_count}")
print(f"Cleaned row count: {cleaned_count}")
print(f"Rows removed:      {removed}")

# =====================
# 3. LOAD INTO SQL
# =====================

conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE sales (
        category TEXT,
        amount REAL
    )
""")

cursor.executemany("INSERT INTO sales VALUES (?, ?)", cleaned_data)
conn.commit()

# =====================
# 4. SQL ANALYSIS
# =====================

print("\n=== SQL RESULTS ===")

# Total, Average, Maximum, Minimum
cursor.execute("""
    SELECT 
        SUM(amount),
        AVG(amount),
        MAX(amount),
        MIN(amount)
    FROM sales
""")

total, average, maximum, minimum = cursor.fetchone()

print(f"Total:   ${total:.2f}")
print(f"Average: ${average:.2f}")
print(f"Maximum: ${maximum:.2f}")
print(f"Minimum: ${minimum:.2f}")

# Grouped result - total sales by category
print("\n=== TOTAL SALES BY CATEGORY ===")

cursor.execute("""
    SELECT category, SUM(amount)
    FROM sales
    GROUP BY category
    ORDER BY SUM(amount) DESC
""")

category_totals = cursor.fetchall()

for category, total_amount in category_totals:
    print(f"{category:<12} ${total_amount:.2f}")

# =====================
# 5. VISUALIZATION
# =====================

print("\n=== SALES BY CATEGORY (BAR CHART) ===")

# Find the max value to scale the bars
max_amount = max(amount for _, amount in category_totals)
bar_width = 40  # max bar length in characters

for category, amount in category_totals:
    bar_length = int((amount / max_amount) * bar_width)
    bar = "#" * bar_length
    print(f"{category:<12} | {bar:<40} ${amount:.2f}")    