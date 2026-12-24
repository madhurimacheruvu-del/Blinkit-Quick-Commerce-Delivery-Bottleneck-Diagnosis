# Blinkit-Quick-Commerce-Delivery-Bottleneck-Diagnosis
Database and Python analysis project
# Setup and reproduction

## 1. Project overview

This project focuses on analysing the provided (synthetic) order dataset using MySQL and Python. The main objective is to examine the available business data, identify important trends and patterns, evaluate business performance, and develop meaningful recommendations based on the analysis.

## 2. Software and environment requirements

The following software tools were used to complete this project:

| Software | Version used | Purpose |
|---|---|---|
| MySQL Community Server | 8.0.46 | Database management and SQL queries |
| MySQL Workbench | 8.0.47 | Executing and managing SQL queries |
| Google Colab | 2026.10 | Running Python programs |

## 3. Execution order and reproduction steps

The project was executed in the following sequence to ensure that the database was created, populated, and analysed correctly.

1. **Database and schema creation:** The `schema.sql` file was executed to create the database and required tables with their respective columns and relationships.

2. **Data loading:** The `load_data.sql` file was executed to insert or import the provided dataset into the corresponding database tables.

3. **Database verification:** The self-check queries (A3 in `queries.sql`) were executed to verify the number of records in each table and validate the two required aggregate sums.

4. **Part A SQL analysis:** The SQL queries corresponding to Part A were executed to retrieve and analyse the required information.

5. **Part B Python analysis:** The Python program was executed to perform the required data processing and analysis.

6. **Part C advanced SQL analysis:** The advanced SQL queries were executed to obtain additional business insights using the required SQL features.

7. **Part D diagnosis and recommendations:** The results obtained from the previous analyses were used to identify business problems, propose a dashboard specification, and recommend prioritised corrective actions.

## 4. Self-check results

### 4.1 Table counts

The following table presents the number of records available in each database table after loading the dataset.

| Table name | Number of records |
|---|---:|
| clusters | 8 |
| dark_stores | 17 |
| categories | 6 |
| orders | 4947 |

### 4.2 Aggregate sum verification

The self-check queries also calculated two aggregate sums to verify the loaded data.
Self-check aggregate results:

| Aggregate | Value |
|---|---:|
| SUM(delivery_minutes) | 45822 |
| SUM(order_value_inr) | 1826582 |

These results serve as verification values to confirm that the data-loading process was completed correctly.

# Part A — Database Design, Data Loading and Verification
## A1 — Create Database and Tables

### Objective
The objective of this task is to create a MySQL database named blinkit_ops and establish four relational tables: clusters, dark_stores, categories and orders.
Each table is designed with an AUTO_INCREMENT primary key. Foreign key relationships are established to maintain referential integrity between the tables. The foreign keys use ON UPDATE CASCADE and ON DELETE SET NULL to ensure that changes to referenced IDs are propagated and deleted references are replaced with NULL values.

### SQL query
The following SQL statements were written in schema.sql:
```sql
CREATE DATABASE IF NOT EXISTS blinkit_ops;

USE blinkit_ops;

CREATE TABLE clusters (
    cluster_id INT AUTO_INCREMENT PRIMARY KEY,
    cluster_name VARCHAR(40) NOT NULL,
    city VARCHAR(20) NOT NULL
) ENGINE=InnoDB;

CREATE TABLE dark_stores (
    store_id INT AUTO_INCREMENT PRIMARY KEY,
    store_name VARCHAR(40) NOT NULL,
    cluster_id INT NULL,
    pickers_on_shift INT NOT NULL,
    FOREIGN KEY (cluster_id)
        REFERENCES clusters(cluster_id)
        ON UPDATE CASCADE
        ON DELETE SET NULL
) ENGINE=InnoDB;

CREATE TABLE categories (
    category_id INT AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(40) NOT NULL
) ENGINE=InnoDB;

CREATE TABLE orders (
    order_id INT AUTO_INCREMENT PRIMARY KEY,
    store_id INT NULL,
    category_id INT NULL,
    order_week INT NOT NULL,
    order_hour INT NOT NULL,
    pick_minutes INT NOT NULL,
    ride_minutes INT NOT NULL,
    delivery_minutes INT NOT NULL,
    within_10_min INT NOT NULL,
    order_value_inr INT NOT NULL,
    day_part VARCHAR(12) NOT NULL,
    FOREIGN KEY (store_id)
        REFERENCES dark_stores(store_id)
        ON UPDATE CASCADE
        ON DELETE SET NULL,
    FOREIGN KEY (category_id)
        REFERENCES categories(category_id)
        ON UPDATE CASCADE
        ON DELETE SET NULL
) ENGINE=InnoDB;
```

### Query output
The database and all four tables were created successfully.

| Database/Table | Status |
|---|---|
| blinkit_ops | Created successfully |
| clusters | Created successfully |
| dark_stores | Created successfully |
| categories | Created successfully |
| orders | Created successfully |

### Interpretation
The database was successfully established with four interconnected tables. Primary keys provide unique identification for records, while foreign keys establish relationships between clusters, dark stores, categories and orders.
The ON UPDATE CASCADE and ON DELETE SET NULL constraints help maintain referential integrity when referenced records are modified or deleted.

## A2 — Generate and Load Dataset
### Objective
The objective of this task is to generate the synthetic Blinkit dataset using the provided Python program and load the generated records into the corresponding MySQL tables.
The Python script generate_data.py generates the dataset and automatically creates a SQL file named load_data.sql, containing the INSERT statements required to populate all four tables.

### Python command
```bash
python3 generate_data.py
```

### Output
```text
{'clusters': 8, 'dark_stores': 17, 'categories': 6, 'orders': 4947}
```


### Data loading procedure
1. Executed generate_data.py to generate the dataset.
2. The program automatically created load_data.sql.
3. Opened MySQL Workbench and executed schema.sql to create the database and tables.
4. Executed load_data.sql in the blinkit_ops database.
5. The generated SQL statements inserted the records into their respective tables.

### Interpretation
The dataset was successfully generated with four groups of records: 8 clusters, 17 dark stores, 6 product categories and 4,947 orders.
The generated load_data.sql file was used to populate the database tables. This completed the data-loading process and provided the dataset required for further SQL queries and Python-based analysis.

## A3 — Verify Record Counts and Aggregate Sums
### Objective
The objective of this task is to verify whether the generated dataset has been loaded correctly into the MySQL database.

Four COUNT(*) queries are used to determine the number of records in each table. An additional query calculates the total delivery time and total order value using the SUM() aggregate function.

### SQL queries
```sql
USE blinkit_ops;

-- Verify the number of clusters
SELECT COUNT(*) AS total_clusters
FROM clusters;

-- Verify the number of dark stores
SELECT COUNT(*) AS total_dark_stores
FROM dark_stores;

-- Verify the number of categories
SELECT COUNT(*) AS total_categories
FROM categories;

-- Verify the number of orders
SELECT COUNT(*) AS total_orders
FROM orders;

-- Calculate aggregate sums
SELECT
    SUM(delivery_minutes) AS total_delivery_minutes,
    SUM(order_value_inr) AS total_order_value_inr
FROM orders;
```
### Query output
### 1. Record count verification
| Table | Total Records |
|---|---:|
| clusters | 8|
| dark_stores | 17 |
| categories | 6 |
| orders | 4,947 |
### 2. Aggregate sum verification
| Total Delivery Minutes | Total Order Value (INR) |
|---:|---:|
| 45,822 | 18,26,582 |
### Interpretation
The record count verification confirms that all four tables contain the expected number of records. The database contains 8 clusters, 17 dark stores, 6 categories and 4,947 orders.
The aggregate calculations show that the combined delivery time across all orders is 45,822 minutes, while the total order value is ₹18,26,582.
Both the record counts and aggregate sums match the expected values specified in the assignment. This confirms that the dataset has been loaded correctly and that the database is ready for further analysis.

## A4a — Orders with Missing Stores
### Find orders whose store does not exist

### Objective
Count orders that do not have a matching store in the dark_stores table.

### SQL query

```sql
-- A4a

SELECT COUNT(*) AS missing_store_orders
FROM orders o
LEFT JOIN dark_stores d
ON o.store_id = d.store_id
WHERE d.store_id IS NULL;
```

### Query output
| missing_store_orders |
|---:|
| 0 |

### Interpretation

This confirms that every order with a non-NULL store ID refers to an existing store.

## A4b — Find every store and its order count

### Objective
Display all stores, including stores that have zero orders, sorted by ascending order count.

### SQL query

```sql
-- A4b

SELECT
    d.store_id,
    d.store_name,
    COUNT(o.order_id) AS order_count
FROM dark_stores d
LEFT JOIN orders o
ON d.store_id = o.store_id
GROUP BY d.store_id, d.store_name
ORDER BY order_count ASC;
```

### Query output


| Store ID | Store Name             | Order Count |
|----------|------------------------|-------------|
| 17       | Thane East Pilot DS-17 | 0           |
| 16       | Bannerghatta DS-16     | 197         |
| 8        | Mulund DS-8            | 206         |
| 7        | Thane West DS-7        | 241         |
| 15       | Electronic City DS-15  | 242         |
| 6        | Nerul DS-6             | 267         |
| 3        | Colaba DS-3            | 284         |
| 14       | MG Road DS-14          | 308         |
| 12       | Marathahalli DS-12     | 309         |
| 5        | Vashi DS-5             | 322         |
| 4        | Worli DS-4             | 331         |
| 11       | Whitefield DS-11       | 337         |
| 1        | Andheri West DS-1      | 339         |
| 10       | HSR Layout DS-10       | 352         |
| 13       | Indiranagar DS-13      | 378         |
| 2        | Bandra West DS-2       | 413         |
| 9        | Koramangala DS-9       | 421         |

### Interpretation

- LEFT JOIN ensures every store appears.
- COUNT(o.order_id) counts actual orders.
- GROUP BY groups orders store-wise.
- ORDER BY sorts stores from lowest to highest order count.

Only one store has zero orders: **Thane East Pilot DS-17** (store 17).

## A4c — Repeat A4b using COUNT(*)

### Objective
Understand the difference between COUNT(*) and COUNT(orders.order_id)

### SQL query

```sql
-- A4c

SELECT
    d.store_id,
    d.store_name,
    COUNT(*) AS order_count
FROM dark_stores d
LEFT JOIN orders o
ON d.store_id = o.store_id
GROUP BY d.store_id, d.store_name
ORDER BY order_count ASC;
```

### Query output

| Store ID | Store Name             | COUNT(*) |
|----------|------------------------|----------|
| 17       | Thane East Pilot DS-17 | 1        |
| 16       | Bannerghatta DS-16     | 197      |
| 8        | Mulund DS-8            | 206      |
| 7        | Thane West DS-7        | 241      |
| 15       | Electronic City DS-15  | 242      |
| 6        | Nerul DS-6             | 267      |
| 3        | Colaba DS-3            | 284      |
| 14       | MG Road DS-14          | 308      |
| 12       | Marathahalli DS-12     | 309      |
| 5        | Vashi DS-5             | 322      |
| 4        | Worli DS-4             | 331      |
| 11       | Whitefield DS-11       | 337      |
| 1        | Andheri West DS-1      | 339      |
| 10       | HSR Layout DS-10       | 352      |
| 13       | Indiranagar DS-13      | 378      |
| 2        | Bandra West DS-2       | 413      |
| 9        | Koramangala DS-9       | 421      |

### Interpretation

In A4b, COUNT(o.order_id) counts only matching order records because NULL values are ignored. Therefore, stores with no orders correctly show zero. In A4c, COUNT(*) counts every resulting row, including the NULL-extended row produced by the LEFT JOIN. Hence, a store with zero orders shows a count of 1 instead of 0. Therefore, COUNT(o.order_id) is the correct method.

## A5 — Transaction Demonstration

### Objective
Temporarily delete orders belonging to store 16 in week 8, verify the change, and restore the original data using ROLLBACK.

### SQL query

```sql
-- A5

START TRANSACTION;
SELECT COUNT(*) AS store16_week8 FROM orders WHERE store_id = 16 AND order_week = 8;
DELETE FROM orders WHERE store_id = 16 AND order_week = 8;
SELECT COUNT(*) AS total_after_delete FROM orders;
ROLLBACK;
SELECT COUNT(*) AS total_after_rollback FROM orders;
```

### Query output
| Step | Count |
| ---- | ----- |
| Store 16, week 8 orders | 33 |
| All orders after DELETE | 4914 |
| All orders after ROLLBACK | 4947 |

### Interpretation

Store 16 had 33 orders in week 8. Deleting them inside the transaction reduced the total from 4947 to 4914, exactly 33 fewer. ROLLBACK restored the deleted records, so the total returned to 4947.

---

# Part B output

## Introduction

Part B focuses on using Python to process the available dataset and perform the required analytical operations. Python dictionaries, lists, loops, functions and other built-in features are used wherever required to organise and analyse the data.

### Objective

The program (`analysis.py`) analyses the generated orders using core Python only. It checks the day-part labels, computes delivery statistics by segment, identifies the three bottleneck patterns, reconciles them with SQL, and tests the slow stage, category effect and weekly fall.

### Python code

```python
from generate_data import build_dataset
data = build_dataset()

# Part B - Python analysis of the generated order dataset

orders = data["orders"]
stores = data["dark_stores"]
clusters = data["clusters"]
categories = data["categories"]

# Build lookup dictionaries.
cluster_lookup = {}
for cluster in clusters:
    cluster_lookup[cluster["cluster_id"]] = (
        cluster["cluster_name"], cluster["city"]
    )

store_lookup = {}
for store in stores:
    cluster_name, city = cluster_lookup[store["cluster_id"]]
    store_lookup[store["store_id"]] = (
        store["store_name"], cluster_name, city
    )

category_lookup = {}
for category in categories:
    category_lookup[category["category_id"]] = category["category_name"]


# Task 1: Day parts.
def day_part(hour):
    if 6 <= hour <= 10:
        return "Morning"
    elif 11 <= hour <= 15:
        return "Afternoon"
    elif 16 <= hour <= 20:
        return "Evening"
    else:
        return "Late night"


print("\n========== TASK 1: DAY PARTS ==========")
test_hours = [6, 10, 11, 15, 16, 20, 21, 23]
for hour in test_hours:
    print("{} -> {}".format(hour, day_part(hour)))

day_part_mismatches = 0
for order in orders:
    if order["day_part"] != day_part(order["order_hour"]):
        day_part_mismatches += 1
print("Day-part mismatches:", day_part_mismatches)


# Task 2: Look-ups and stores with no orders.
print("\n========== TASK 2: LOOK-UPS AND ZERO-ORDER STORES ==========")
print("Store lookup:", store_lookup)
print("Category lookup:", category_lookup)

stores_with_orders = set()
for order in orders:
    stores_with_orders.add(order["store_id"])

zero_order_stores = []
for store in stores:
    if store["store_id"] not in stores_with_orders:
        zero_order_stores.append(store)

print("Stores with zero orders ({}):".format(len(zero_order_stores)))
for store in zero_order_stores:
    details = store_lookup[store["store_id"]]
    print("- {}: {} ({}, {})".format(
        store["store_id"], details[0], details[1], details[2]
    ))
print("Total orders loaded:", len(orders))


# Task 3: Reusable statistics function.
def segment_stats(rows):
    n = len(rows)
    if n == 0:
        return (0, 0.0, 0.0, 0.0, None)

    compliant_count = 0
    delivery_sum = 0
    delivery_counts = {}

    for row in rows:
        delivery = row["delivery_minutes"]
        delivery_sum += delivery
        if delivery <= 10:
            compliant_count += 1
        if delivery not in delivery_counts:
            delivery_counts[delivery] = 0
        delivery_counts[delivery] += 1

    compliance_pct = 100.0 * compliant_count / n
    mean_delivery = delivery_sum / n

    squared_deviation_sum = 0.0
    for row in rows:
        difference = row["delivery_minutes"] - mean_delivery
        squared_deviation_sum += difference ** 2
    std_dev = (squared_deviation_sum / n) ** 0.5

    highest_frequency = -1
    mode = None
    for delivery, frequency in delivery_counts.items():
        if (frequency > highest_frequency or
                (frequency == highest_frequency and
                 (mode is None or delivery < mode))):
            highest_frequency = frequency
            mode = delivery

    return (n, compliance_pct, mean_delivery, std_dev, mode)


print("\n========== TASK 3: OVERALL STATISTICS ==========")
overall_stats = segment_stats(orders)
print("(n, compliance_pct, mean_delivery, std_dev, mode):")
print("({}, {:.1f}, {:.2f}, {:.2f}, {})".format(
    overall_stats[0], overall_stats[1], overall_stats[2],
    overall_stats[3], overall_stats[4]
))

flag_disagreements = 0
for order in orders:
    computed_flag = 1 if order["delivery_minutes"] <= 10 else 0
    if computed_flag != order["within_10_min"]:
        flag_disagreements += 1
print("Flag disagreements:", flag_disagreements)


# Helper for grouping and printing segment tables.
def add_to_group(grouping, key, order):
    if key not in grouping:
        grouping[key] = []
    grouping[key].append(order)


def print_segment_table(title, grouping, key_sort=None):
    print("\n--- {} ---".format(title))
    print("{:<32} {:>7} {:>13} {:>13} {:>12} {:>8}".format(
        "Segment", "Orders", "Compliance %", "Mean mins", "Std dev", "Mode"
    ))
    keys = list(grouping.keys())
    if key_sort is not None:
        keys.sort(key=key_sort)
    else:
        keys.sort()
    for key in keys:
        stats = segment_stats(grouping[key])
        print("{:<32} {:>7} {:>13.1f} {:>13.2f} {:>12.2f} {:>8}".format(
            str(key), stats[0], stats[1], stats[2], stats[3], stats[4]
        ))


# Task 4: Hour, cluster, category and day-part tables.
print("\n========== TASK 4: SEGMENT TABLES ==========")
by_hour = {}
by_cluster = {}
by_category = {}
by_day_part = {}

for order in orders:
    add_to_group(by_hour, order["order_hour"], order)
    store_details = store_lookup[order["store_id"]]
    add_to_group(by_cluster, store_details[1], order)
    add_to_group(by_category, category_lookup[order["category_id"]], order)
    add_to_group(by_day_part, day_part(order["order_hour"]), order)

print_segment_table("HOUR TABLE", by_hour, key_sort=lambda value: value)
print_segment_table("CLUSTER TABLE", by_cluster)
print_segment_table("CATEGORY TABLE", by_category)
day_part_order = {"Morning": 1, "Afternoon": 2, "Evening": 3, "Late night": 4}
print_segment_table("DAY-PART TABLE", by_day_part,
                    key_sort=lambda value: day_part_order[value])

eligible_hours = []
for hour, rows in by_hour.items():
    if len(rows) >= 100:
        stats = segment_stats(rows)
        eligible_hours.append((hour, stats[1]))

if eligible_hours:
    lowest_hour = eligible_hours[0]
    highest_hour = eligible_hours[0]
    for item in eligible_hours:
        if item[1] < lowest_hour[1]:
            lowest_hour = item
        if item[1] > highest_hour[1]:
            highest_hour = item
    print("Hour with lowest compliance (at least 100 orders): {} ({:.1f}%)".format(
        lowest_hour[0], lowest_hour[1]
    ))
    print("Hour with highest compliance (at least 100 orders): {} ({:.1f}%)".format(
        highest_hour[0], highest_hour[1]
    ))
else:
    print("No hour has at least 100 orders.")


# Task 5: The 32 cluster/day-part cells and three bottleneck patterns.
print("\n========== TASK 5: CELLS AND BOTTLENECK PATTERNS ==========")
cells = {}
for cluster in clusters:
    for part in ["Morning", "Afternoon", "Evening", "Late night"]:
        cells[(cluster["cluster_name"], part)] = []

for order in orders:
    cluster_name = store_lookup[order["store_id"]][1]
    key = (cluster_name, day_part(order["order_hour"]))
    cells[key].append(order)

print("{:<32} {:>7} {:>13} {:>13} {:>12} {:>8}".format(
    "Cell (cluster, day part)", "Orders", "Compliance %", "Mean mins", "Std dev", "Mode"
))
for key in cells:
    stats = segment_stats(cells[key])
    print("{:<32} {:>7} {:>13.1f} {:>13.2f} {:>12.2f} {:>8}".format(
        "{} | {}".format(key[0], key[1]), stats[0], stats[1],
        stats[2], stats[3], stats[4]
    ))

qualifying_cells = []
nonqualifying_cells = []
for key, rows in cells.items():
    stats = segment_stats(rows)
    if stats[0] >= 100:
        qualifying_cells.append((key, stats[1], stats[0]))
    else:
        nonqualifying_cells.append((key, stats[1], stats[0]))

print("Qualifying cells (at least 100 orders):", len(qualifying_cells))

bottleneck_patterns = []
remaining = qualifying_cells[:]
for rank in range(1, 4):
    if not remaining:
        break
    lowest = remaining[0]
    for item in remaining:
        if item[1] < lowest[1]:
            lowest = item
    bottleneck_patterns.append(lowest)
    remaining.remove(lowest)

print("\nTHREE BOTTLENECK PATTERNS (lowest compliance among qualifying cells)")
for rank, item in enumerate(bottleneck_patterns, start=1):
    key = item[0]
    rows = cells[key]
    late_count = 0
    for order in rows:
        if order["delivery_minutes"] > 10:
            late_count += 1
    print("Rank {}: {} | {} | orders={} | compliance={:.1f}% | late_orders={}".format(
        rank, key[0], key[1], item[2], item[1], late_count
    ))

if nonqualifying_cells:
    excluded_lowest = nonqualifying_cells[0]
    for item in nonqualifying_cells:
        if item[1] < excluded_lowest[1]:
            excluded_lowest = item
    print("Lowest-compliance non-qualifying cell: {} | {} | orders={} | compliance={:.1f}%".format(
        excluded_lowest[0][0], excluded_lowest[0][1],
        excluded_lowest[2], excluded_lowest[1]
    ))
else:
    print("There are no non-qualifying cells.")


# Task 6: SQL reconciliation table.
# SQL values must be copied from the user's Part C query results (C5 and C9).
print("\n========== TASK 6: SQL RECONCILIATION ==========")
print("Fill the SQL columns below from Part C queries C5 and C9.")
print("Do not invent SQL values. 'match' is yes only after comparing the actual SQL results.")
print("{:<31} {:>12} {:>12} {:>15} {:>15} {:>15} {:>15} {:>8}".format(
    "Cell", "Orders Py", "Orders SQL", "Compliance Py", "Compliance SQL",
    "Late Py", "Late SQL", "Match"
))
for item in bottleneck_patterns:
    key = item[0]
    rows = cells[key]
    stats = segment_stats(rows)
    late_count = 0
    for order in rows:
        if order["delivery_minutes"] > 10:
            late_count += 1
    print("{:<31} {:>12} {:>12} {:>15.1f} {:>15} {:>15} {:>15} {:>8}".format(
        "{} | {}".format(key[0], key[1]), stats[0], "FILL C5/C9",
        stats[1], "FILL C5/C9", late_count, "FILL C5/C9", "PENDING"
    ))


# Task 7: Stage analysis and category-driven verdicts.
print("\n========== TASK 7: STAGE AND CATEGORY ANALYSIS ==========")
all_pick_mean = sum(order["pick_minutes"] for order in orders) / len(orders)
all_ride_mean = sum(order["ride_minutes"] for order in orders) / len(orders)
print("Overall mean pick minutes: {:.2f}".format(all_pick_mean))
print("Overall mean ride minutes: {:.2f}".format(all_ride_mean))

for rank, item in enumerate(bottleneck_patterns, start=1):
    key = item[0]
    rows = cells[key]
    pick_mean = sum(order["pick_minutes"] for order in rows) / len(rows)
    ride_mean = sum(order["ride_minutes"] for order in rows) / len(rows)
    pick_excess = pick_mean - all_pick_mean
    ride_excess = ride_mean - all_ride_mean

    if pick_excess >= 0.5 and pick_excess > ride_excess:
        stage = "picking"
    elif ride_excess >= 0.5 and ride_excess > pick_excess:
        stage = "riding"
    else:
        stage = "neither"

    print("\nPattern {}: {} | {}".format(rank, key[0], key[1]))
    print("Mean pick: {:.2f}; excess over all orders: {:.2f}".format(
        pick_mean, pick_excess
    ))
    print("Mean ride: {:.2f}; excess over all orders: {:.2f}".format(
        ride_mean, ride_excess
    ))
    print("Stage label:", stage)

    cell_compliance = segment_stats(rows)[1]
    category_groups = {}
    for order in rows:
        add_to_group(category_groups, category_lookup[order["category_id"]], order)

    category_driven = False
    category_results = []
    for category_name in sorted(category_groups):
        category_rows = category_groups[category_name]
        if len(category_rows) >= 20:
            category_compliance = segment_stats(category_rows)[1]
            gap = cell_compliance - category_compliance
            print("Category: {} | orders={} | compliance={:.1f}% | gap={:.1f} pp".format(
                category_name, len(category_rows), category_compliance, gap
            ))
            if gap >= 20.0:
                category_driven = True
                category_results.append((category_name, category_rows))

    print("category-driven: {}".format("yes" if category_driven else "no"))

    for category_name, category_rows in category_results:
        other_rows = []
        category_order_ids = set()
        for order in category_rows:
            category_order_ids.add(order["order_id"])
        for order in rows:
            if order["order_id"] not in category_order_ids:
                other_rows.append(order)

        category_pick_mean = sum(
            order["pick_minutes"] for order in category_rows
        ) / len(category_rows)
        if other_rows:
            other_pick_mean = sum(
                order["pick_minutes"] for order in other_rows
            ) / len(other_rows)
        else:
            other_pick_mean = 0.0
        print("Category {} mean pick: {:.2f}; other cell orders mean pick: {:.2f}".format(
            category_name, category_pick_mean, other_pick_mean
        ))


# Task 8: City-level week 1-2 versus week 7-8 comparison.
print("\n========== TASK 8: CITY WEEKLY COMPARISON ==========")
bottleneck_keys = set()
for item in bottleneck_patterns:
    bottleneck_keys.add(item[0])

def city_period_stats(city_orders, first_weeks):
    selected = []
    for order in city_orders:
        if first_weeks:
            if order["order_week"] in (1, 2):
                selected.append(order)
        else:
            if order["order_week"] in (7, 8):
                selected.append(order)
    return segment_stats(selected)


for city in sorted(set(cluster[1] for cluster in cluster_lookup.values())):
    city_orders = []
    city_outside_orders = []

    for order in orders:
        store_details = store_lookup[order["store_id"]]
        if store_details[2] == city:
            city_orders.append(order)
            cell_key = (
                store_details[1], day_part(order["order_hour"])
            )
            if cell_key not in bottleneck_keys:
                city_outside_orders.append(order)

    all_early = city_period_stats(city_orders, True)
    all_late = city_period_stats(city_orders, False)
    outside_early = city_period_stats(city_outside_orders, True)
    outside_late = city_period_stats(city_outside_orders, False)

    print("\nCity:", city)
    print("All orders: weeks 1-2 n={} compliance={:.1f}%".format(
        all_early[0], all_early[1]
    ))
    print("All orders: weeks 7-8 n={} compliance={:.1f}%".format(
        all_late[0], all_late[1]
    ))
    print("All-orders compliance fall (weeks 1-2 minus weeks 7-8): {:.1f} pp".format(
        all_early[1] - all_late[1]
    ))
    print("Outside bottlenecks: weeks 1-2 n={} compliance={:.1f}%".format(
        outside_early[0], outside_early[1]
    ))
    print("Outside bottlenecks: weeks 7-8 n={} compliance={:.1f}%".format(
        outside_late[0], outside_late[1]
    ))
    print("Outside-bottleneck compliance fall (weeks 1-2 minus weeks 7-8): {:.1f} pp".format(
        outside_early[1] - outside_late[1]
    ))

print("\n========== END OF PART B ==========")
```

### Program output

```text
========== TASK 1: DAY PARTS ==========
6 -> Morning
10 -> Morning
11 -> Afternoon
15 -> Afternoon
16 -> Evening
20 -> Evening
21 -> Late night
23 -> Late night
Day-part mismatches: 0

========== TASK 2: LOOK-UPS AND ZERO-ORDER STORES ==========
Store lookup: {1: ('Andheri West DS-1', 'Andheri-Bandra West', 'Mumbai'), 2: ('Bandra West DS-2', 'Andheri-Bandra West', 'Mumbai'), 3: ('Colaba DS-3', 'South Mumbai', 'Mumbai'), 4: ('Worli DS-4', 'South Mumbai', 'Mumbai'), 5: ('Vashi DS-5', 'Navi Mumbai', 'Mumbai'), 6: ('Nerul DS-6', 'Navi Mumbai', 'Mumbai'), 7: ('Thane West DS-7', 'Thane-Mulund', 'Mumbai'), 8: ('Mulund DS-8', 'Thane-Mulund', 'Mumbai'), 9: ('Koramangala DS-9', 'Koramangala-HSR', 'Bengaluru'), 10: ('HSR Layout DS-10', 'Koramangala-HSR', 'Bengaluru'), 11: ('Whitefield DS-11', 'Whitefield-Marathahalli', 'Bengaluru'), 12: ('Marathahalli DS-12', 'Whitefield-Marathahalli', 'Bengaluru'), 13: ('Indiranagar DS-13', 'Indiranagar-CBD', 'Bengaluru'), 14: ('MG Road DS-14', 'Indiranagar-CBD', 'Bengaluru'), 15: ('Electronic City DS-15', 'Electronic City-Bannerghatta', 'Bengaluru'), 16: ('Bannerghatta DS-16', 'Electronic City-Bannerghatta', 'Bengaluru'), 17: ('Thane East Pilot DS-17', 'Thane-Mulund', 'Mumbai')}
Category lookup: {1: 'Fresh Produce', 2: 'Dairy and Eggs', 3: 'Snacks and Beverages', 4: 'Staples and Grains', 5: 'Personal Care', 6: 'Home and Cleaning'}
Stores with zero orders (1):
- 17: Thane East Pilot DS-17 (Thane-Mulund, Mumbai)
Total orders loaded: 4947

========== TASK 3: OVERALL STATISTICS ==========
(n, compliance_pct, mean_delivery, std_dev, mode):
(4947, 76.7, 9.26, 2.08, 9)
Flag disagreements: 0

========== TASK 4: SEGMENT TABLES ==========

--- HOUR TABLE ---
Segment                           Orders  Compliance %     Mean mins      Std dev     Mode
6                                     61          77.0          8.95         1.79        9
7                                    116          86.2          8.84         1.60       10
8                                    291          77.0          9.27         2.02        9
9                                    391          73.9          9.32         2.19        9
10                                   222          76.6          9.35         2.04        9
11                                   239          80.3          9.03         1.88        9
12                                   320          79.7          9.09         1.91        8
13                                   363          77.7          9.08         2.02        9
14                                   226          84.1          9.05         1.88        9
15                                   190          81.6          9.14         1.65        9
16                                   255          75.3          9.45         2.37       10
17                                   273          74.7          9.49         2.35        8
18                                   428          72.9          9.41         2.23        9
19                                   559          73.2          9.43         2.25        9
20                                   446          74.7          9.39         2.22        8
21                                   306          75.8          9.23         1.84        9
22                                   170          82.9          8.99         1.77        9
23                                    91          71.4          9.30         1.95        9

--- CLUSTER TABLE ---
Segment                           Orders  Compliance %     Mean mins      Std dev     Mode
Andheri-Bandra West                  752          52.5         10.63         2.62       10
Electronic City-Bannerghatta         439          80.0          9.21         1.59        9
Indiranagar-CBD                      686          89.9          8.46         1.64        9
Koramangala-HSR                      773          78.3          9.13         2.01        8
Navi Mumbai                          589          82.9          9.01         1.60        9
South Mumbai                         615          92.0          8.27         1.62        8
Thane-Mulund                         447          75.2          9.32         1.90        9
Whitefield-Marathahalli              646          67.2          9.85         2.08        9

--- CATEGORY TABLE ---
Segment                           Orders  Compliance %     Mean mins      Std dev     Mode
Dairy and Eggs                       923          77.4          9.24         2.03        9
Fresh Produce                       1158          73.1          9.41         2.21        9
Home and Cleaning                    552          77.0          9.36         2.08        9
Personal Care                        523          80.7          9.10         2.01        9
Snacks and Beverages                1012          78.3          9.11         2.09        9
Staples and Grains                   779          76.0          9.31         1.96        9

--- DAY-PART TABLE ---
Segment                           Orders  Compliance %     Mean mins      Std dev     Mode
Morning                             1081          76.8          9.24         2.04        9
Afternoon                           1338          80.3          9.08         1.90        9
Evening                             1961          73.9          9.43         2.27        9
Late night                           567          77.2          9.17         1.84        9
Hour with lowest compliance (at least 100 orders): 18 (72.9%)
Hour with highest compliance (at least 100 orders): 7 (86.2%)

========== TASK 5: CELLS AND BOTTLENECK PATTERNS ==========
Cell (cluster, day part)          Orders  Compliance %     Mean mins      Std dev     Mode
Andheri-Bandra West | Morning        166          78.9          9.00         1.77        9
Andheri-Bandra West | Afternoon      205          82.0          9.12         1.68       10
Andheri-Bandra West | Evening        294           9.2         13.04         1.83       13
Andheri-Bandra West | Late night      87          79.3          9.14         1.72        9
South Mumbai | Morning               125          88.8          8.46         1.71        9
South Mumbai | Afternoon             174          94.8          8.10         1.60        8
South Mumbai | Evening               260          91.9          8.26         1.59        8
South Mumbai | Late night             56          91.1          8.45         1.55        9
Navi Mumbai | Morning                122          84.4          9.07         1.50        9
Navi Mumbai | Afternoon              158          80.4          9.17         1.61        8
Navi Mumbai | Evening                238          82.8          8.96         1.60        9
Navi Mumbai | Late night              71          85.9          8.72         1.65        9
Thane-Mulund | Morning               110          80.0          9.11         1.60        9
Thane-Mulund | Afternoon             111          82.9          8.98         1.67        9
Thane-Mulund | Evening               177          85.3          8.90         1.61        9
Thane-Mulund | Late night             49          10.2         12.08         1.64       11
Koramangala-HSR | Morning            172          88.4          8.79         1.53        9
Koramangala-HSR | Afternoon          214          59.8          9.99         2.58        8
Koramangala-HSR | Evening            293          83.6          8.78         1.73        8
Koramangala-HSR | Late night          94          85.1          8.94         1.43        8
Whitefield-Marathahalli | Morning     151          23.8         11.90         2.22       12
Whitefield-Marathahalli | Afternoon     174          79.3          9.22         1.63        9
Whitefield-Marathahalli | Evening     247          81.0          9.26         1.57       10
Whitefield-Marathahalli | Late night      74          81.1          9.09         1.47        9
Indiranagar-CBD | Morning            156          92.3          8.29         1.54        8
Indiranagar-CBD | Afternoon          177          91.0          8.55         1.62        9
Indiranagar-CBD | Evening            271          89.7          8.45         1.66        8
Indiranagar-CBD | Late night          82          84.1          8.61         1.77        8
Electronic City-Bannerghatta | Morning      79          82.3          9.22         1.65        9
Electronic City-Bannerghatta | Afternoon     125          76.0          9.34         1.63        9
Electronic City-Bannerghatta | Evening     181          81.8          9.10         1.58        9
Electronic City-Bannerghatta | Late night      54          79.6          9.24         1.43        9
Qualifying cells (at least 100 orders): 23

THREE BOTTLENECK PATTERNS (lowest compliance among qualifying cells)
Rank 1: Andheri-Bandra West | Evening | orders=294 | compliance=9.2% | late_orders=267
Rank 2: Whitefield-Marathahalli | Morning | orders=151 | compliance=23.8% | late_orders=115
Rank 3: Koramangala-HSR | Afternoon | orders=214 | compliance=59.8% | late_orders=86
Lowest-compliance non-qualifying cell: Thane-Mulund | Late night | orders=49 | compliance=10.2%

========== TASK 6: SQL RECONCILIATION ==========
Fill the SQL columns below from Part C queries C5 and C9.
Do not invent SQL values. 'match' is yes only after comparing the actual SQL results.
Cell                               Orders Py   Orders SQL   Compliance Py  Compliance SQL         Late Py        Late SQL    Match
Andheri-Bandra West | Evening            294   FILL C5/C9             9.2      FILL C5/C9             267      FILL C5/C9  PENDING
Whitefield-Marathahalli | Morning          151   FILL C5/C9            23.8      FILL C5/C9             115      FILL C5/C9  PENDING
Koramangala-HSR | Afternoon              214   FILL C5/C9            59.8      FILL C5/C9              86      FILL C5/C9  PENDING


========== TASK 7: STAGE AND CATEGORY ANALYSIS ==========")
all_pick_mean = sum(order["pick_minutes"] for order in orders) / len(orders)
all_ride_mean = sum(order["ride_minutes"] for order in orders) / len(orders)
print("Overall mean pick minutes: {:.2f}".format(all_pick_mean))
print("Overall mean ride minutes: {:.2f}".format(all_ride_mean))

for rank, item in enumerate(bottleneck_patterns, start=1):
    key = item[0]
    rows = cells[key]
    pick_mean = sum(order["pick_minutes"] for order in rows) / len(rows)
    ride_mean = sum(order["ride_minutes"] for order in rows) / len(rows)
    pick_excess = pick_mean - all_pick_mean
    ride_excess = ride_mean - all_ride_mean

    if pick_excess >= 0.5 and pick_excess > ride_excess:
        stage = "picking"
    elif ride_excess >= 0.5 and ride_excess > pick_excess:
        stage = "riding"
    else:
        stage = "neither"

    print("\nPattern {}: {} | {}".format(rank, key[0], key[1]))
    print("Mean pick: {:.2f}; excess over all orders: {:.2f}".format(
        pick_mean, pick_excess
    ))
    print("Mean ride: {:.2f}; excess over all orders: {:.2f}".format(
        ride_mean, ride_excess
    ))
    print("Stage label:", stage)

    cell_compliance = segment_stats(rows)[1]
    category_groups = {}
    for order in rows:
        add_to_group(category_groups, category_lookup[order["category_id"]], order)

    category_driven = False
    category_results = []
    for category_name in sorted(category_groups):
        category_rows = category_groups[category_name]
        if len(category_rows) >= 20:
            category_compliance = segment_stats(category_rows)[1]
            gap = cell_compliance - category_compliance
            print("Category: {} | orders={} | compliance={:.1f}% | gap={:.1f} pp".format(
                category_name, len(category_rows), category_compliance, gap
            ))
            if gap >= 20.0:
                category_driven = True
                category_results.append((category_name, category_rows))

    print("category-driven: {}".format("yes" if category_driven else "no"))

    for category_name, category_rows in category_results:
        other_rows = []
        category_order_ids = set()
        for order in category_rows:
            category_order_ids.add(order["order_id"])
        for order in rows:
            if order["order_id"] not in category_order_ids:
                other_rows.append(order)

        category_pick_mean = sum(
            order["pick_minutes"] for order in category_rows
        ) / len(category_rows)
        if other_rows:
            other_pick_mean = sum(
                order["pick_minutes"] for order in other_rows
            ) / len(other_rows)
        else:
            other_pick_mean = 0.0
        print("Category {} mean pick: {:.2f}; other cell orders mean pick: {:.2f}".format(
            category_name, category_pick_mean, other_pick_mean
        ))


# Task 8: City-level week 1-2 versus week 7-8 comparison.
print("\n========== TASK 8: CITY WEEKLY COMPARISON ==========")
bottleneck_keys = set()
for item in bottleneck_patterns:
    bottleneck_keys.add(item[0])

def city_period_stats(city_orders, first_weeks):
    selected = []
    for order in city_orders:
        if first_weeks:
            if order["order_week"] in (1, 2):
                selected.append(order)
        else:
            if order["order_week"] in (7, 8):
                selected.append(order)
    return segment_stats(selected)


for city in sorted(set(cluster[1] for cluster in cluster_lookup.values())):
    city_orders = []
    city_outside_orders = []

    for order in orders:
        store_details = store_lookup[order["store_id"]]
        if store_details[2] == city:
            city_orders.append(order)
            cell_key = (
                store_details[1], day_part(order["order_hour"])
            )
            if cell_key not in bottleneck_keys:
                city_outside_orders.append(order)

    all_early = city_period_stats(city_orders, True)
    all_late = city_period_stats(city_orders, False)
    outside_early = city_period_stats(city_outside_orders, True)
    outside_late = city_period_stats(city_outside_orders, False)

    print("\nCity:", city)
    print("All orders: weeks 1-2 n={} compliance={:.1f}%".format(
        all_early[0], all_early[1]
    ))
    print("All orders: weeks 7-8 n={} compliance={:.1f}%".format(
        all_late[0], all_late[1]
    ))
    print("All-orders compliance fall (weeks 1-2 minus weeks 7-8): {:.1f} pp".format(
        all_early[1] - all_late[1]
    ))
    print("Outside bottlenecks: weeks 1-2 n={} compliance={:.1f}%".format(
        outside_early[0], outside_early[1]
    ))
    print("Outside bottlenecks: weeks 7-8 n={} compliance={:.1f}%".format(
        outside_late[0], outside_late[1]
    ))
    print("Outside-bottleneck compliance fall (weeks 1-2 minus weeks 7-8): {:.1f} pp".format(
        outside_early[1] - outside_late[1]
    ))

print("\n========== END OF PART B ==========")
```

### Program output

```text
========== TASK 1: DAY PARTS ==========
6 -> Morning
10 -> Morning
11 -> Afternoon
15 -> Afternoon
16 -> Evening
20 -> Evening
21 -> Late night
23 -> Late night
Day-part mismatches: 0

========== TASK 2: LOOK-UPS AND ZERO-ORDER STORES ==========
Store lookup: {1: ('Andheri West DS-1', 'Andheri-Bandra West', 'Mumbai'), 2: ('Bandra West DS-2', 'Andheri-Bandra West', 'Mumbai'), 3: ('Colaba DS-3', 'South Mumbai', 'Mumbai'), 4: ('Worli DS-4', 'South Mumbai', 'Mumbai'), 5: ('Vashi DS-5', 'Navi Mumbai', 'Mumbai'), 6: ('Nerul DS-6', 'Navi Mumbai', 'Mumbai'), 7: ('Thane West DS-7', 'Thane-Mulund', 'Mumbai'), 8: ('Mulund DS-8', 'Thane-Mulund', 'Mumbai'), 9: ('Koramangala DS-9', 'Koramangala-HSR', 'Bengaluru'), 10: ('HSR Layout DS-10', 'Koramangala-HSR', 'Bengaluru'), 11: ('Whitefield DS-11', 'Whitefield-Marathahalli', 'Bengaluru'), 12: ('Marathahalli DS-12', 'Whitefield-Marathahalli', 'Bengaluru'), 13: ('Indiranagar DS-13', 'Indiranagar-CBD', 'Bengaluru'), 14: ('MG Road DS-14', 'Indiranagar-CBD', 'Bengaluru'), 15: ('Electronic City DS-15', 'Electronic City-Bannerghatta', 'Bengaluru'), 16: ('Bannerghatta DS-16', 'Electronic City-Bannerghatta', 'Bengaluru'), 17: ('Thane East Pilot DS-17', 'Thane-Mulund', 'Mumbai')}
Category lookup: {1: 'Fresh Produce', 2: 'Dairy and Eggs', 3: 'Snacks and Beverages', 4: 'Staples and Grains', 5: 'Personal Care', 6: 'Home and Cleaning'}
Stores with zero orders (1):
- 17: Thane East Pilot DS-17 (Thane-Mulund, Mumbai)
Total orders loaded: 4947

========== TASK 3: OVERALL STATISTICS ==========
(n, compliance_pct, mean_delivery, std_dev, mode):
(4947, 76.7, 9.26, 2.08, 9)
Flag disagreements: 0

========== TASK 4: SEGMENT TABLES ==========

--- HOUR TABLE ---
Segment                           Orders  Compliance %     Mean mins      Std dev     Mode
6                                     61          77.0          8.95         1.79        9
7                                    116          86.2          8.84         1.60       10
8                                    291          77.0          9.27         2.02        9
9                                    391          73.9          9.32         2.19        9
10                                   222          76.6          9.35         2.04        9
11                                   239          80.3          9.03         1.88        9
12                                   320          79.7          9.09         1.91        8
13                                   363          77.7          9.08         2.02        9
14                                   226          84.1          9.05         1.88        9
15                                   190          81.6          9.14         1.65        9
16                                   255          75.3          9.45         2.37       10
17                                   273          74.7          9.49         2.35        8
18                                   428          72.9          9.41         2.23        9
19                                   559          73.2          9.43         2.25        9
20                                   446          74.7          9.39         2.22        8
21                                   306          75.8          9.23         1.84        9
22                                   170          82.9          8.99         1.77        9
23                                    91          71.4          9.30         1.95        9

--- CLUSTER TABLE ---
Segment                           Orders  Compliance %     Mean mins      Std dev     Mode
Andheri-Bandra West                  752          52.5         10.63         2.62       10
Electronic City-Bannerghatta         439          80.0          9.21         1.59        9
Indiranagar-CBD                      686          89.9          8.46         1.64        9
Koramangala-HSR                      773          78.3          9.13         2.01        8
Navi Mumbai                          589          82.9          9.01         1.60        9
South Mumbai                         615          92.0          8.27         1.62        8
Thane-Mulund                         447          75.2          9.32         1.90        9
Whitefield-Marathahalli              646          67.2          9.85         2.08        9

--- CATEGORY TABLE ---
Segment                           Orders  Compliance %     Mean mins      Std dev     Mode
Dairy and Eggs                       923          77.4          9.24         2.03        9
Fresh Produce                       1158          73.1          9.41         2.21        9
Home and Cleaning                    552          77.0          9.36         2.08        9
Personal Care                        523          80.7          9.10         2.01        9
Snacks and Beverages                1012          78.3          9.11         2.09        9
Staples and Grains                   779          76.0          9.31         1.96        9

--- DAY-PART TABLE ---
Segment                           Orders  Compliance %     Mean mins      Std dev     Mode
Morning                             1081          76.8          9.24         2.04        9
Afternoon                           1338          80.3          9.08         1.90        9
Evening                             1961          73.9          9.43         2.27        9
Late night                           567          77.2          9.17         1.84        9
Hour with lowest compliance (at least 100 orders): 18 (72.9%)
Hour with highest compliance (at least 100 orders): 7 (86.2%)

========== TASK 5: CELLS AND BOTTLENECK PATTERNS ==========
Cell (cluster, day part)          Orders  Compliance %     Mean mins      Std dev     Mode
Andheri-Bandra West | Morning        166          78.9          9.00         1.77        9
Andheri-Bandra West | Afternoon      205          82.0          9.12         1.68       10
Andheri-Bandra West | Evening        294           9.2         13.04         1.83       13
Andheri-Bandra West | Late night      87          79.3          9.14         1.72        9
South Mumbai | Morning               125          88.8          8.46         1.71        9
South Mumbai | Afternoon             174          94.8          8.10         1.60        8
South Mumbai | Evening               260          91.9          8.26         1.59        8
South Mumbai | Late night             56          91.1          8.45         1.55        9
Navi Mumbai | Morning                122          84.4          9.07         1.50        9
Navi Mumbai | Afternoon              158          80.4          9.17         1.61        8
Navi Mumbai | Evening                238          82.8          8.96         1.60        9
Navi Mumbai | Late night              71          85.9          8.72         1.65        9
Thane-Mulund | Morning               110          80.0          9.11         1.60        9
Thane-Mulund | Afternoon             111          82.9          8.98         1.67        9
Thane-Mulund | Evening               177          85.3          8.90         1.61        9
Thane-Mulund | Late night             49          10.2         12.08         1.64       11
Koramangala-HSR | Morning            172          88.4          8.79         1.53        9
Koramangala-HSR | Afternoon          214          59.8          9.99         2.58        8
Koramangala-HSR | Evening            293          83.6          8.78         1.73        8
Koramangala-HSR | Late night          94          85.1          8.94         1.43        8
Whitefield-Marathahalli | Morning     151          23.8         11.90         2.22       12
Whitefield-Marathahalli | Afternoon     174          79.3          9.22         1.63        9
Whitefield-Marathahalli | Evening     247          81.0          9.26         1.57       10
Whitefield-Marathahalli | Late night      74          81.1          9.09         1.47        9
Indiranagar-CBD | Morning            156          92.3          8.29         1.54        8
Indiranagar-CBD | Afternoon          177          91.0          8.55         1.62        9
Indiranagar-CBD | Evening            271          89.7          8.45         1.66        8
Indiranagar-CBD | Late night          82          84.1          8.61         1.77        8
Electronic City-Bannerghatta | Morning      79          82.3          9.22         1.65        9
Electronic City-Bannerghatta | Afternoon     125          76.0          9.34         1.63        9
Electronic City-Bannerghatta | Evening     181          81.8          9.10         1.58        9
Electronic City-Bannerghatta | Late night      54          79.6          9.24         1.43        9
Qualifying cells (at least 100 orders): 23

THREE BOTTLENECK PATTERNS (lowest compliance among qualifying cells)
Rank 1: Andheri-Bandra West | Evening | orders=294 | compliance=9.2% | late_orders=267
Rank 2: Whitefield-Marathahalli | Morning | orders=151 | compliance=23.8% | late_orders=115
Rank 3: Koramangala-HSR | Afternoon | orders=214 | compliance=59.8% | late_orders=86
Lowest-compliance non-qualifying cell: Thane-Mulund | Late night | orders=49 | compliance=10.2%

========== TASK 6: SQL RECONCILIATION ==========
Fill the SQL columns below from Part C queries C5 and C9.
Do not invent SQL values. 'match' is yes only after comparing the actual SQL results.
Cell                               Orders Py   Orders SQL   Compliance Py  Compliance SQL         Late Py        Late SQL    Match
Andheri-Bandra West | Evening            294   FILL C5/C9             9.2      FILL C5/C9             267      FILL C5/C9  PENDING
Whitefield-Marathahalli | Morning          151   FILL C5/C9            23.8      FILL C5/C9             115      FILL C5/C9  PENDING
Koramangala-HSR | Afternoon              214   FILL C5/C9            59.8      FILL C5/C9              86      FILL C5/C9  PENDING


SQL figures are from C5 and C9.

| Cell | Orders (Python) | Orders (SQL) | Compliance % (Python) | Compliance % (SQL) | Late (Python) | Late (SQL) | Match |
|---- | ---------------- | ----------- | ---------------------- | ------------------ | ------------- | ---------- | ----- |
| Andheri-Bandra West, Evening | 294 | 294 | 9.2 | 9.2 | 267 | 267 | yes |
| Whitefield-Marathahalli, Morning | 151 | 151 | 23.8 | 23.8 | 115 | 115 | yes |
| Koramangala-HSR, Afternoon | 214 | 214 | 59.8 | 59.8 | 86 | 86 | yes |

========== TASK 7: STAGE AND CATEGORY ANALYSIS ==========
Overall mean pick minutes: 3.86
Overall mean ride minutes: 5.40

Pattern 1: Andheri-Bandra West | Evening
Mean pick: 7.59; excess over all orders: 3.73
Mean ride: 5.45; excess over all orders: 0.05
Stage label: picking
Category: Dairy and Eggs | orders=46 | compliance=6.5% | gap=2.7 pp
Category: Fresh Produce | orders=71 | compliance=9.9% | gap=-0.7 pp
Category: Home and Cleaning | orders=36 | compliance=13.9% | gap=-4.7 pp
Category: Personal Care | orders=36 | compliance=11.1% | gap=-1.9 pp
Category: Snacks and Beverages | orders=61 | compliance=6.6% | gap=2.6 pp
Category: Staples and Grains | orders=44 | compliance=9.1% | gap=0.1 pp
category-driven: no

Pattern 2: Whitefield-Marathahalli | Morning
Mean pick: 3.58; excess over all orders: -0.28
Mean ride: 8.32; excess over all orders: 2.92
Stage label: riding
Category: Dairy and Eggs | orders=34 | compliance=20.6% | gap=3.3 pp
Category: Fresh Produce | orders=37 | compliance=29.7% | gap=-5.9 pp
Category: Snacks and Beverages | orders=34 | compliance=20.6% | gap=3.3 pp
category-driven: no

Pattern 3: Koramangala-HSR | Afternoon
Mean pick: 4.83; excess over all orders: 0.97
Mean ride: 5.16; excess over all orders: -0.25
Stage label: picking
Category: Dairy and Eggs | orders=32 | compliance=90.6% | gap=-30.8 pp
Category: Fresh Produce | orders=71 | compliance=8.5% | gap=51.4 pp
Category: Home and Cleaning | orders=25 | compliance=76.0% | gap=-16.2 pp
Category: Personal Care | orders=20 | compliance=95.0% | gap=-35.2 pp
Category: Snacks and Beverages | orders=42 | compliance=88.1% | gap=-28.3 pp
Category: Staples and Grains | orders=24 | compliance=75.0% | gap=-15.2 pp
category-driven: yes
Category Fresh Produce mean pick: 7.52; other cell orders mean pick: 3.49

========== TASK 8: CITY WEEKLY COMPARISON ==========

City: Bengaluru
All orders: weeks 1-2 n=562 compliance=84.9%
All orders: weeks 7-8 n=698 compliance=72.6%
All-orders compliance fall (weeks 1-2 minus weeks 7-8): 12.2 pp
Outside bottlenecks: weeks 1-2 n=475 compliance=89.1%
Outside bottlenecks: weeks 7-8 n=590 compliance=78.0%
Outside-bottleneck compliance fall (weeks 1-2 minus weeks 7-8): 11.1 pp

City: Mumbai
All orders: weeks 1-2 n=574 compliance=80.8%
All orders: weeks 7-8 n=639 compliance=66.7%
All-orders compliance fall (weeks 1-2 minus weeks 7-8): 14.2 pp
Outside bottlenecks: weeks 1-2 n=512 compliance=87.7%
Outside bottlenecks: weeks 7-8 n=547 compliance=77.5%
Outside-bottleneck compliance fall (weeks 1-2 minus weeks 7-8): 10.2 pp

========== END OF PART B ==========
```

### SQL reconciliation (Task 6)

The program prints placeholders for the SQL columns; the completed comparison is shown below.


# Part C — Diagnostic queries in SQL

### Introduction

Part C involves advanced SQL analysis to derive deeper insights from the database. The queries use advanced SQL concepts such as Common Table Expressions (CTEs), window functions, ranking operations and aggregate functions wherever required.

## C1 — C10

### SQL query

```sql
-- C1
SELECT
    c.city,
    COUNT(*) AS orders,
    ROUND(100.0 * SUM(o.within_10_min) / COUNT(*), 1)
        AS compliance_pct,
    ROUND(AVG(o.delivery_minutes), 2)
        AS avg_delivery_minutes
FROM orders o
JOIN dark_stores ds
    ON o.store_id = ds.store_id
JOIN clusters c
    ON ds.cluster_id = c.cluster_id
GROUP BY c.city
ORDER BY c.city;
-- C2
SELECT
    o.order_hour,
    COUNT(*) AS orders,
    ROUND(100.0 * SUM(o.within_10_min) / COUNT(*), 1)
        AS compliance_pct,
    ROUND(AVG(o.delivery_minutes), 2)
        AS avg_delivery_minutes
FROM orders o
GROUP BY o.order_hour
ORDER BY o.order_hour;
-- C3
SELECT
    c.cluster_name,
    c.city,
    COUNT(*) AS orders,
    ROUND(100.0 * SUM(o.within_10_min) / COUNT(*), 1)
        AS compliance_pct,
    ROUND(AVG(o.delivery_minutes), 2)
        AS avg_delivery_minutes
FROM orders o
JOIN dark_stores ds
    ON o.store_id = ds.store_id
JOIN clusters c
    ON ds.cluster_id = c.cluster_id
GROUP BY c.cluster_id, c.cluster_name, c.city
ORDER BY compliance_pct ASC;
-- C4
SELECT
    cat.category_name,
    COUNT(*) AS orders,
    ROUND(100.0 * SUM(o.within_10_min) / COUNT(*), 1)
        AS compliance_pct,
    ROUND(AVG(o.delivery_minutes), 2)
        AS avg_delivery_minutes
FROM orders o
JOIN categories cat
    ON o.category_id = cat.category_id
GROUP BY cat.category_id, cat.category_name
ORDER BY compliance_pct ASC;
-- C5
WITH cell_stats AS (
    SELECT
        c.cluster_name,
        o.day_part,
        COUNT(*) AS orders,
        ROUND(
            100.0 * SUM(o.within_10_min) / COUNT(*), 1
        ) AS compliance_pct
    FROM orders o
    JOIN dark_stores ds
        ON o.store_id = ds.store_id
    JOIN clusters c
        ON ds.cluster_id = c.cluster_id
    GROUP BY c.cluster_id, c.cluster_name, o.day_part
    HAVING COUNT(*) >= 100
),

ranked_cells AS (
    SELECT
        cluster_name,
        day_part,
        orders,
        compliance_pct,
        RANK() OVER (
            ORDER BY compliance_pct ASC
        ) AS rnk
    FROM cell_stats
)

SELECT
    cluster_name,
    day_part,
    orders,
    compliance_pct,
    rnk
FROM ranked_cells
WHERE rnk <= 3
ORDER BY rnk;
-- C6
WITH cluster_stats AS (
    SELECT
        c.city,
        c.cluster_name,
        COUNT(*) AS orders,
        ROUND(
            100.0 * SUM(o.within_10_min) / COUNT(*), 1
        ) AS compliance_pct
    FROM orders o
    JOIN dark_stores ds
        ON o.store_id = ds.store_id
    JOIN clusters c
        ON ds.cluster_id = c.cluster_id
    GROUP BY c.cluster_id, c.city, c.cluster_name
),

ranked_clusters AS (
    SELECT
        city,
        cluster_name,
        orders,
        compliance_pct,
        RANK() OVER (
            PARTITION BY city
            ORDER BY compliance_pct ASC
        ) AS rnk
    FROM cluster_stats
)

SELECT
    city,
    cluster_name,
    orders,
    compliance_pct
FROM ranked_clusters
WHERE rnk = 1
ORDER BY city;
-- C7
WITH store_stats AS (
    SELECT
        ds.store_id,
        ds.store_name,
        COUNT(*) AS orders,
        ROUND(
            100.0 * SUM(o.within_10_min) / COUNT(*), 1
        ) AS compliance_pct
    FROM orders o
    JOIN dark_stores ds
        ON o.store_id = ds.store_id
    GROUP BY ds.store_id, ds.store_name
)

SELECT
    store_id,
    store_name,
    orders,
    compliance_pct
FROM store_stats
WHERE compliance_pct < (
    SELECT
        100.0 * SUM(within_10_min) / COUNT(*) - 20.0
    FROM orders
)
ORDER BY compliance_pct ASC;
-- C8
SELECT
    c.city,
    o.order_week,
    COUNT(*) AS orders,
    ROUND(
        100.0 * SUM(o.within_10_min) / COUNT(*), 1
    ) AS compliance_pct
FROM orders o
JOIN dark_stores ds
    ON o.store_id = ds.store_id
JOIN clusters c
    ON ds.cluster_id = c.cluster_id
GROUP BY c.city, o.order_week
ORDER BY c.city, o.order_week;
-- C9
SELECT
    c.cluster_name,
    o.day_part,
    COUNT(*) AS late_orders,
    SUM(o.order_value_inr) AS late_order_value_inr
FROM orders o
JOIN dark_stores ds
    ON o.store_id = ds.store_id
JOIN clusters c
    ON ds.cluster_id = c.cluster_id
WHERE o.delivery_minutes > 10
GROUP BY c.cluster_id, c.cluster_name, o.day_part
ORDER BY late_orders DESC
LIMIT 3;
-- C9b
SELECT
    COUNT(*) AS total_late_orders
FROM orders
WHERE delivery_minutes > 10;
**C10(a)**

SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT order_id) AS distinct_order_id,
    COUNT(DISTINCT store_id) AS distinct_store_id,
    COUNT(DISTINCT category_id) AS distinct_category_id,
    COUNT(DISTINCT order_hour) AS distinct_order_hour,
    COUNT(DISTINCT day_part) AS distinct_day_part
FROM orders;
**C10(b)**

CREATE INDEX idx_orders_store_hour
ON orders (store_id, order_hour);
```

### Query output

**C1. City-wise performance**

| City      | Orders | Compliance (%) | Avg Delivery (minutes) |
|-----------|-------:|---------------:|-----------------------:|
| Bengaluru | 2544   | 78.9           | 9.15                   |
| Mumbai    | 2403   | 74.3           | 9.39                   |


**C2. Hour-wise performance**

| Order Hour | Orders | Compliance (%) | Avg Delivery (minutes) |
|-----------:|-------:|---------------:|-----------------------:|
| 6  | 61  | 77.0 | 8.95 |
| 7  | 116 | 86.2 | 8.84 |
| 8  | 291 | 77.0 | 9.27 |
| 9  | 391 | 73.9 | 9.32 |
| 10 | 222 | 76.6 | 9.35 |
| 11 | 239 | 80.3 | 9.03 |
| 12 | 320 | 79.7 | 9.09 |
| 13 | 363 | 77.7 | 9.08 |
| 14 | 226 | 84.1 | 9.05 |
| 15 | 190 | 81.6 | 9.14 |
| 16 | 255 | 75.3 | 9.45 |
| 17 | 273 | 74.7 | 9.49 |
| 18 | 428 | 72.9 | 9.41 |
| 19 | 559 | 73.2 | 9.43 |
| 20 | 446 | 74.7 | 9.39 |
| 21 | 306 | 75.8 | 9.23 |
| 22 | 170 | 82.9 | 8.99 |
| 23 | 91  | 71.4 | 9.30 |


**C3. Cluster-wise performance**

| Cluster Name                 | City      | Orders | Compliance (%) | Avg Delivery (minutes) |
|------------------------------|-----------|-------:|---------------:|-----------------------:|
| Andheri-Bandra West          | Mumbai    | 752 | 52.5 | 10.63 |
| Whitefield-Marathahalli      | Bengaluru | 646 | 67.2 | 9.85 |
| Thane-Mulund                 | Mumbai    | 447 | 75.2 | 9.32 |
| Koramangala-HSR              | Bengaluru | 773 | 78.3 | 9.13 |
| Electronic City-Bannerghatta | Bengaluru | 439 | 80.0 | 9.21 |
| Navi Mumbai                  | Mumbai    | 589 | 82.9 | 9.01 |
| Indiranagar-CBD              | Bengaluru | 686 | 89.9 | 8.46 |
| South Mumbai                 | Mumbai    | 615 | 92.0 | 8.27 |


**C4. Category-wise performance**

| Category Name       | Orders | Compliance (%) | Avg Delivery (minutes) |
|---------------------|-------:|---------------:|-----------------------:|
| Fresh Produce       | 1158 | 73.1 | 9.41 |
| Staples and Grains  | 779  | 76.0 | 9.31 |
| Home and Cleaning   | 552  | 77.0 | 9.36 |
| Dairy and Eggs      | 923  | 77.4 | 9.24 |
| Snacks and Beverages| 1012 | 78.3 | 9.11 |
| Personal Care       | 523  | 80.7 | 9.10 |


**C5. Three lowest-compliance qualifying bottleneck cells**

| Cluster Name            | Day Part  | Orders | Compliance (%) | Rank |
|-------------------------|-----------|-------:|---------------:|-----:|
| Andheri-Bandra West     | Evening   | 294 | 9.2  | 1 |
| Whitefield-Marathahalli | Morning   | 151 | 23.8 | 2 |
| Koramangala-HSR         | Afternoon | 214 | 59.8 | 3 |


**C6. Lowest-compliance cluster in each city**

| City      | Cluster Name            | Orders | Compliance (%) |
|-----------|-------------------------|-------:|---------------:|
| Bengaluru | Whitefield-Marathahalli | 646 | 67.2 |
| Mumbai    | Andheri-Bandra West     | 752 | 52.5 |


**C7. Stores more than 20 percentage points below overall compliance**

| Store ID | Store Name         | Orders | Compliance (%) |
|---------:|--------------------|-------:|---------------:|
| 1        | Andheri West DS-1  | 339    | 52.2           |
| 2        | Bandra West DS-2   | 413    | 52.8           |


**C8. City-wise weekly performance**

| City      | Order Week | Orders | Compliance (%) |
|-----------|-----------:|-------:|---------------:|
| Bengaluru | 1 | 273 | 85.0 |
| Bengaluru | 2 | 289 | 84.8 |
| Bengaluru | 3 | 296 | 83.1 |
| Bengaluru | 4 | 302 | 78.5 |
| Bengaluru | 5 | 339 | 80.2 |
| Bengaluru | 6 | 347 | 77.2 |
| Bengaluru | 7 | 343 | 72.6 |
| Bengaluru | 8 | 355 | 72.7 |
| Mumbai    | 1 | 287 | 83.6 |
| Mumbai    | 2 | 287 | 78.0 |
| Mumbai    | 3 | 297 | 75.8 |
| Mumbai    | 4 | 308 | 75.6 |
| Mumbai    | 5 | 288 | 74.7 |
| Mumbai    | 6 | 297 | 74.7 |
| Mumbai    | 7 | 317 | 62.8 |
| Mumbai    | 8 | 322 | 70.5 |


**C9. Top three cluster/day-part combinations by late orders**

| Cluster Name            | Day Part  | Late Orders | Late Order Value (INR) |
|-------------------------|-----------|------------:|-----------------------:|
| Andheri-Bandra West     | Evening   | 267         | 100062                 |
| Whitefield-Marathahalli | Morning   | 115         | 39178                  |
| Koramangala-HSR         | Afternoon | 86          | 28377                  |


**C9b. Total late orders**

| Total Late Orders |
|------------------:|
| 1155              |


**C10. Index selectivity and composite index**

**C10(a). Distinct counts and selectivity**

| Column Name | Distinct Values | Total Rows | Selectivity |
|-------------|----------------:|-----------:|------------:|
| order_id    | 4947            | 4947       | 1.0000      |
| store_id    | 16              | 4947       | 0.0032      |
| category_id | 6               | 4947       | 0.0012      |
| order_hour  | 18              | 4947       | 0.0036      |
| day_part    | 4               | 4947       | 0.0008      |


**C10(b). Composite index details**

Result of `SHOW INDEX` after creating the index:

| Table  | Non_unique | Key_name              | Seq_in_index | Column_name | Index_type |
|--------|-----------:|-----------------------|-------------:|-------------|------------|
| orders | 1          | idx_orders_store_hour | 1            | store_id    | BTREE      |
| orders | 1          | idx_orders_store_hour | 2            | order_hour  | BTREE      |

**C10(c). Which filters can the index serve?**

| Query filter | Can idx_orders_store_hour serve it efficiently? | Why |
| ------------ | ----------------------------------------------- | --- |
| store_id = 5 | Yes | store_id is the leftmost column of the index. |
| store_id = 5 AND order_hour = 19 | Yes, best of the three | Both columns are used, left to right, which narrows the rows furthest.|
| order_hour = 19 | No | The leftmost column is missing from the filter, so MySQL cannot seek directly on order_hour.|


### Interpretation

- Bengaluru has higher compliance (78.9%) than Mumbai (74.3%).
- Andheri-Bandra West (52.5%) and Whitefield-Marathahalli (67.2%) are the weakest clusters in their cities.
- Andheri West DS-1 and Bandra West DS-2 are more than 20 points below overall compliance.
- C5 and C9 identify the same three cluster and day-part combinations.
- The composite index helps filters that start with `store_id`, but not a filter on `order_hour` alone.

# Part D — Diagnosis, dashboard specification and three prioritised fixes

## Introduction
The purpose of this section is to examine the business situation using the findings obtained from the database and Python analysis. The available results are used to identify potential problems, understand their possible causes, and determine areas that require improvement.

### D1. Bottleneck diagnosis

## D1. Business Findings and Hypothesis Testing
1. Identified bottleneck patterns
The following table presents the three major delivery bottlenecks identified from the analysis.

| Rank | Cluster | City | Day Part | Total Orders | Compliance (%) | Late Orders | Share of All Late Orders (%) | Main Bottleneck Stage | Category-Driven |
|---:|---|---|---|---:|---:|---:|---:|---|---|
| 1 | Andheri-Bandra West | Mumbai | Evening | 294 | 9.2 | 267 | 23.1 | Picking | No |
| 2 | Whitefield-Marathahalli | Bengaluru | Morning | 151 | 23.8 | 115 | 10.0 | Riding | No |
| 3 | Koramangala-HSR | Bengaluru | Afternoon | 214 | 59.8 | 86 | 7.4 | Picking | Yes |

### H1
**Hypothesis:** In each of the three bottleneck patterns the delay comes from one stage only.\
**Test:** Stage excesses from Part B task 7 in analysis.py.\
**Numbers:**

| Pattern | Pick excess (min) | Ride excess (min) | Verdict |
|---|---:|---:|---|
| Andheri-Bandra West, Evening | 3.73 | 0.05 | Confirmed |
| Whitefield-Marathahalli, Morning | -0.28 | 2.92 | Confirmed |
| Koramangala-HSR, Afternoon | 0.97 | -0.25 | Confirmed |

**Verdict:** Confirmed for all three patterns.

Each cell has exactly one stage at least 0.5 minute above the overall average, so each fix can target one stage.

### H2
**Hypothesis:** Fresh Produce orders are slow in every cluster, not in one place only.\
**Test:** Query -- D1-H2, which excludes the Koramangala-HSR Afternoon cell.\
**Numbers:**

| Category group | Orders | Compliance (%) |
|---|---:|---:|
| All other categories | 3646 | 77.4 |
| Fresh Produce | 1087 | 77.4 |

**Verdict:** Rejected (the difference is under 2 points).

Outside that one cell Fresh Produce performs the same as other categories, so its problem is local.

### H3
**Hypothesis:** The three bottleneck patterns explain the fall in compliance between weeks 1–2 and weeks 7–8 in both cities.\
**Test:** Part B task 8 in analysis.py.\
**Numbers:**

| City | Fall, all orders (points) | Fall outside the three patterns (points) | Points that disappear | Verdict |
|---|---:|---:|---:|---|
| Bengaluru | 12.2 | 11.1 | 1.2 | Rejected |
| Mumbai | 14.2 | 10.2 | 4.0 | Rejected |


**Verdict:** Rejected for both cities (the remaining fall is 5 points or more).

A large decline remains in both cities that the three fixes will not address.

## 2. Hypothesis testing
### H1: Delivery delays are caused by a specific operational stage
**Hypothesis:** Each identified bottleneck is mainly caused by either picking delays or riding delays.
| Total Orders | On-Time Compliance (%) | Late Orders | Bottleneck Late-Order Share (%) |
|--------------|------------------------|-------------|---------------------------------|
| 4947         | 76.7                   | 1155        | 40.5                            |

### Evidence and findings:

### Pattern 1 – Andheri-Bandra West, Evening
- Picking time excess: 3.73 minutes.
- Riding time excess: 0.05 minutes.
- Identified bottleneck stage: Picking.
- Verdict: Confirmed – Picking time exceeds the overall average by at least 0.5 minutes, while riding time does not.
### Pattern 2 – Whitefield-Marathahalli, Morning
- Picking time excess: -0.28 minutes.
- Riding time excess: 2.92 minutes.
- Identified bottleneck stage: Riding.
- Verdict: Confirmed – Riding time exceeds the overall average by at least 0.5 minutes, while picking time does not.
### Pattern 3 – Koramangala-HSR, Afternoon
- Picking time excess: 0.97 minutes.
- Riding time excess: -0.25 minutes.
- Identified bottleneck stage: Picking.
- Verdict: Confirmed – Picking time exceeds the overall average by at least 0.5 minutes, while riding time does not.

Overall H1 verdict: Confirmed for all three bottleneck patterns.

### H2: Fresh Produce is slow across the business
**Hypothesis:** Fresh Produce orders are slow in every cluster, not in one place only.

### Evidence and findings:
The following output was obtained using the -- D1-H2 SQL query.
| Category Group | Orders | Compliance (%) |
|---|---:|---:|
| All Other Categories | 3646 | 77.4 |
| Fresh Produce | 1087 | 77.4 |

- Fresh Produce compliance: 77.4%.
- Other categories compliance: 77.4%.
- Compliance difference: 0.0 percentage points.
- Decision rule: Outside the excluded cell, Fresh Produce compliance must be at least 2 percentage points lower than other categories to support the hypothesis.
- Verdict: Rejected – Both category groups have equal compliance, so Fresh Produce is not responsible for lower overall compliance outside the excluded bottleneck.
### H3: The three bottlenecks explain the fall in compliance
**Hypothesis:** The three bottleneck patterns explain the fall in compliance between weeks 1–2 and weeks 7–8 in both cities.

### Evidence and findings:
| City | Weeks 1–2 Compliance (%) | Weeks 7–8 Compliance (%) | Overall Decline (pp) | Outside-Bottleneck Decline (pp) |
|---|---:|---:|---:|---:|
| Bengaluru | 84.9 | 72.6 | 12.2 | 11.1 |
| Mumbai | 80.8 | 66.7 | 14.2 | 10.2 |

- Bengaluru outside-bottleneck compliance decline: 11.1 percentage points.
- Mumbai outside-bottleneck compliance decline: 10.2 percentage points.
- Decision rule: If the outside-bottleneck decline is at least 5 percentage points, the hypothesis is rejected because the decline persists beyond the three bottlenecks.
- Verdict: Rejected – Both cities show a decline greater than 5 percentage points even after excluding the bottleneck patterns.

### D2 — Dashboard specification
## 1. Dashboard title
Blinkit Operations Performance and Delivery Efficiency Dashboard
## 2. Dashboard objective
The proposed dashboard is designed to provide a clear and interactive overview of business performance. It will help decision-makers monitor important performance indicators, compare different business segments, identify trends and understand areas requiring improvement.
The dashboard specifically addresses the delivery bottlenecks identified in D1 by highlighting poor delivery compliance in Andheri-Bandra West during Evening, Whitefield-Marathahalli during Morning and Koramangala-HSR during Afternoon. It also helps monitor picking and riding delays and compare performance across categories and weeks.

## 3. Key Performance Indicators (KPIs)
The dashboard will display the following important business metrics:

| KPI | Actual Value | Description | Business Purpose |
|---|---|---|---|
| Total Orders | 4,947 | Total number of orders analysed | Shows the overall business volume |
| On-Time Delivery Compliance | 76.7% | Percentage of orders delivered within 10 minutes | Measures delivery efficiency |
| Late Orders | 1,155 | Number of orders taking more than 10 minutes | Shows the scale of delivery delays |
| Bottleneck Contribution | 40.5% | Percentage of all late orders from the three identified bottlenecks | Identifies the contribution of major problem areas |

# SQL code — KPI calculation
```sql
-- D2 KPI calculation

SELECT
    COUNT(*) AS total_orders,

    ROUND(
        100.0 * SUM(within_10_min) / COUNT(*),
        1
    ) AS on_time_compliance_pct,

    SUM(
        CASE
            WHEN within_10_min = 0 THEN 1
            ELSE 0
        END
    ) AS late_orders,

    ROUND(
        100.0 *
        SUM(
            CASE
                WHEN
                    (store_id IN (
                        SELECT ds.store_id
                        FROM dark_stores ds
                        JOIN clusters c
                            ON ds.cluster_id = c.cluster_id
                        WHERE c.cluster_name = 'Andheri-Bandra West'
                    ) AND day_part = 'Evening')

                    OR

                    (store_id IN (
                        SELECT ds.store_id
                        FROM dark_stores ds
                        JOIN clusters c
                            ON ds.cluster_id = c.cluster_id
                        WHERE c.cluster_name = 'Whitefield-Marathahalli'
                    ) AND day_part = 'Morning')

                    OR

                    (store_id IN (
                        SELECT ds.store_id
                        FROM dark_stores ds
                        JOIN clusters c
                            ON ds.cluster_id = c.cluster_id
                        WHERE c.cluster_name = 'Koramangala-HSR'
                    ) AND day_part = 'Afternoon')

                THEN CASE WHEN within_10_min = 0 THEN 1 ELSE 0 END
                ELSE 0
            END
        )
        /
        SUM(CASE WHEN within_10_min = 0 THEN 1 ELSE 0 END),
        1
    ) AS bottleneck_late_order_share_pct

FROM orders;
```

# Expected output
| KPI | Value |
|---|---:|
| Total Orders | 4,947 |
| On-Time Delivery Compliance | 76.7% |
| Total Late Orders | 1,155 |
| Late Orders from Three Bottlenecks | 468 |
| Bottleneck Contribution to Late Orders | 40.5% |


## 4. Proposed charts and visualisations
The dashboard will contain four main visualisations.

| Visualisation | Chart Type | Information Displayed | Purpose |
|---|---|---|---|
| Weekly Delivery Compliance | Line Chart | Weekly compliance percentages for Bengaluru and Mumbai | Identifies changes in delivery performance over time |
| Hourly Delivery Compliance | Bar Chart | Order count and compliance percentage for each hour | Identifies hours with poor delivery performance |
| Cluster and Day-Part Performance | Heat Map | Compliance percentage for each cluster and day-part combination | Highlights operational bottlenecks |
| Late Orders by Bottleneck | Pie Chart | Late-order contribution from the three bottlenecks and all other cells | Shows where most late orders originate |

## 4.1 Weekly delivery compliance — Line chart
### SQL query

```sql
-- D2.1 Weekly delivery compliance

SELECT
    c.city,
    o.order_week,
    COUNT(*) AS total_orders,

    ROUND(
        100.0 * SUM(o.within_10_min) / COUNT(*),
        1
    ) AS compliance_pct

FROM orders o
JOIN dark_stores ds
    ON o.store_id = ds.store_id
JOIN clusters c
    ON ds.cluster_id = c.cluster_id

GROUP BY c.city, o.order_week
ORDER BY o.order_week, c.city;
```


### Output:
| City      | Week | Orders | Compliance (%) |
|-----------|------|--------|----------------|
| Bengaluru | 1    | 273    | 85.0           |
| Bengaluru | 2    | 289    | 84.8           |
| Bengaluru | 3    | 296    | 83.1           |
| Bengaluru | 4    | 302    | 78.5           |
| Bengaluru | 5    | 339    | 80.2           |
| Bengaluru | 6    | 347    | 77.2           |
| Bengaluru | 7    | 343    | 72.6           |
| Bengaluru | 8    | 355    | 72.7           |
| Mumbai    | 1    | 287    | 83.6           |
| Mumbai    | 2    | 287    | 78.0           |
| Mumbai    | 3    | 297    | 75.8           |
| Mumbai    | 4    | 308    | 75.6           |
| Mumbai    | 5    | 288    | 74.7           |
| Mumbai    | 6    | 297    | 74.7           |
| Mumbai    | 7    | 317    | 62.8           |
| Mumbai    | 8    | 322    | 70.5           |


### Interpretation:
Both cities show a decline in delivery compliance towards the later weeks. Mumbai experiences a particularly noticeable drop in Week 7.

## 4.2 Hourly delivery compliance — Bar chart
### SQL query

```sql
-- D2.2 Hourly delivery compliance

SELECT
    order_hour,
    COUNT(*) AS total_orders,

    ROUND(
        100.0 * SUM(within_10_min) / COUNT(*),
        1
    ) AS compliance_pct,

    ROUND(AVG(delivery_minutes), 2)
        AS avg_delivery_minutes

FROM orders
GROUP BY order_hour
ORDER BY order_hour;
```


## Output:
| Hour | Orders | Compliance (%) | Avg Delivery (Minutes) |
|------|--------|----------------|------------------------|
| 6    | 61     | 77.0           | 8.95                   |
| 7    | 116    | 86.2           | 8.84                   |
| 8    | 291    | 77.0           | 9.27                   |
| 9    | 391    | 73.9           | 9.32                   |
| 10   | 222    | 76.6           | 9.35                   |
| 11   | 239    | 80.3           | 9.03                   |
| 12   | 320    | 79.7           | 9.09                   |
| 13   | 363    | 77.7           | 9.08                   |
| 14   | 226    | 84.1           | 9.05                   |
| 15   | 190    | 81.6           | 9.14                   |
| 16   | 255    | 75.3           | 9.45                   |
| 17   | 273    | 74.7           | 9.49                   |
| 18   | 428    | 72.9           | 9.41                   |
| 19   | 559    | 73.2           | 9.43                   |
| 20   | 446    | 74.7           | 9.39                   |
| 21   | 306    | 75.8           | 9.23                   |
| 22   | 170    | 82.9           | 8.99                   |
| 23   | 91     | 71.4           | 9.30                   |


### Interpretation:
The evening hours, particularly 18:00–20:00, have relatively low compliance and high order volumes. This makes evening operations an important area for improvement.

## 4.3 Cluster and day-part performance — Heat map
### SQL query

```sql
-- D2.3 Cluster and day-part performance

SELECT
    c.cluster_name,
    o.day_part,

    COUNT(*) AS total_orders,

    ROUND(
        100.0 * SUM(o.within_10_min) / COUNT(*),
        1
    ) AS compliance_pct,

    SUM(
        CASE
            WHEN o.within_10_min = 0 THEN 1
            ELSE 0
        END
    ) AS late_orders

FROM orders o
JOIN dark_stores ds
    ON o.store_id = ds.store_id
JOIN clusters c
    ON ds.cluster_id = c.cluster_id

GROUP BY c.cluster_name, o.day_part

ORDER BY
    c.cluster_name,
    FIELD(
        o.day_part,
        'Morning',
        'Afternoon',
        'Evening',
        'Late night'
    );
```

### Output:
| Cluster | Day Part | Total Orders | Compliance (%) |
|---|---|---:|---:|
| Andheri-Bandra West | Morning | 166 | 78.9 |
| Andheri-Bandra West | Afternoon | 205 | 82.0 |
| Andheri-Bandra West | Evening | 294 | 9.2 |
| Andheri-Bandra West | Late night | 87 | 79.3 |
| South Mumbai | Morning | 125 | 88.8 |
| South Mumbai | Afternoon | 174 | 94.8 |
| South Mumbai | Evening | 260 | 91.9 |
| South Mumbai | Late night | 56 | 91.1 |
| Navi Mumbai | Morning | 122 | 84.4 |
| Navi Mumbai | Afternoon | 158 | 80.4 |
| Navi Mumbai | Evening | 238 | 82.8 |
| Navi Mumbai | Late night | 71 | 85.9 |
| Thane-Mulund | Morning | 110 | 80.0 |
| Thane-Mulund | Afternoon | 111 | 82.9 |
| Thane-Mulund | Evening | 177 | 85.3 |
| Thane-Mulund | Late night | 49 | 10.2 |
| Koramangala-HSR | Morning | 172 | 88.4 |
| Koramangala-HSR | Afternoon | 214 | 59.8 |
| Koramangala-HSR | Evening | 293 | 83.6 |
| Koramangala-HSR | Late night | 94 | 85.1 |
| Whitefield-Marathahalli | Morning | 151 | 23.8 |
| Whitefield-Marathahalli | Afternoon | 174 | 79.3 |
| Whitefield-Marathahalli | Evening | 247 | 81.0 |
| Whitefield-Marathahalli | Late night | 74 | 81.1 |
| Indiranagar-CBD | Morning | 156 | 92.3 |
| Indiranagar-CBD | Afternoon | 177 | 91.0 |
| Indiranagar-CBD | Evening | 271 | 89.7 |
| Indiranagar-CBD | Late night | 82 | 84.1 |
| Electronic City-Bannerghatta | Morning | 79 | 82.3 |
| Electronic City-Bannerghatta | Afternoon | 125 | 76.0 |
| Electronic City-Bannerghatta | Evening | 181 | 81.8 |
| Electronic City-Bannerghatta | Late night | 54 | 79.6 |

### Interpretation:
The heat map highlights three major problem areas: Andheri-Bandra West Evening, Whitefield-Marathahalli Morning and Koramangala-HSR Afternoon. These cells have substantially lower compliance than most other segments.

## 4.4 Late orders by bottleneck — Pie chart
### SQL query

```sql
-- D2.4 Late orders by bottleneck

SELECT
    CASE
        WHEN c.cluster_name = 'Andheri-Bandra West'
             AND o.day_part = 'Evening'
            THEN 'Andheri-Bandra West - Evening'

        WHEN c.cluster_name = 'Whitefield-Marathahalli'
             AND o.day_part = 'Morning'
            THEN 'Whitefield-Marathahalli - Morning'

        WHEN c.cluster_name = 'Koramangala-HSR'
             AND o.day_part = 'Afternoon'
            THEN 'Koramangala-HSR - Afternoon'

        ELSE 'All Other Cells'
    END AS pattern_name,

    SUM(
        CASE
            WHEN o.within_10_min = 0 THEN 1
            ELSE 0
        END
    ) AS late_orders

FROM orders o
JOIN dark_stores ds
    ON o.store_id = ds.store_id
JOIN clusters c
    ON ds.cluster_id = c.cluster_id

GROUP BY pattern_name
ORDER BY late_orders DESC;
```


### Output:
| Pattern | Late Orders | Share of Total Late Orders (%) |
|---|---:|---:|
| Andheri-Bandra West - Evening | 267 | 23.1 |
| Whitefield-Marathahalli - Morning | 115 | 10.0 |
| Koramangala-HSR - Afternoon | 86 | 7.4 |
| All Other Cells | 687 | 59.5 |
| **Total** | **1155** | **100.0** |

The query returns the late-order counts; the share column is each count divided by 1,155 total late orders.

### Interpretation:
The three identified bottlenecks contribute 40.5% of all late orders. The remaining 59.5% originate from other operational segments, showing that improvements should not be limited to the three major bottlenecks.

## 5. Dashboard filters
The following filters are proposed to allow users to examine specific portions of the business data.

| Filter | Function |
|---|---|
| Week | Select a particular week or compare selected weeks |
| Store | View performance for an individual dark store |
| Category | Examine delivery performance for a specific product category |
| City | Compare Bengaluru and Mumbai |
| Day Part | Filter Morning, Afternoon, Evening or Late night orders |

Note: A calendar date-range filter is not included because the dataset contains order_week rather than an actual order date. The Week filter is used instead.
SQL code — Example of filtered dashboard data
The following query demonstrates how to examine performance by city, store, category and week.

### SQL query
```sql
-- D2.5: Filterable store and category performance

SELECT
    c.city,
    ds.store_name,
    cat.category_name,
    o.order_week,

    COUNT(*) AS total_orders,

    ROUND(
        100.0 * SUM(o.within_10_min) / COUNT(*),
        1
    ) AS compliance_pct,

    ROUND(AVG(o.delivery_minutes), 2)
        AS avg_delivery_minutes

FROM orders o
JOIN dark_stores ds
    ON o.store_id = ds.store_id
JOIN clusters c
    ON ds.cluster_id = c.cluster_id
JOIN categories cat
    ON o.category_id = cat.category_id

GROUP BY
    c.city,
    ds.store_name,
    cat.category_name,
    o.order_week

ORDER BY
    c.city,
    ds.store_name,
    o.order_week;
```

### Output summary:
| Description | Result |
|---|---:|
| Total orders analysed | 4,947 |
| Cities | 2 |
| Active stores | 16 |
| Product categories | 6 |
| Order weeks | 8 |
| Total grouped output rows | 758 |

## 6. Dashboard layout
The dashboard will be organised into the following sections:
1. Top section: Dashboard title and four KPI cards displaying total orders, on-time compliance, late orders and bottleneck contribution.
2. Middle section: Weekly delivery compliance line chart and hourly compliance bar chart.
3. Lower section: Cluster and day-part performance heat map, along with the late-orders pie chart.
4. Side or top filter panel: Interactive filters for week, store, category, city and day part.

**Proposed layout**

### BLINKIT OPERATIONS PERFORMANCE DASHBOARD

| TOTAL ORDERS | ON-TIME COMPLIANCE | LATE ORDERS | BOTTLENECK CONTRIBUTION |
| :---: | :---: | :---: | :---: |
| **4,947** | **76.7%** | **1,155** | **40.5%** |

<br>

| Weekly Delivery Compliance | Hourly Compliance |
| :---: | :---: |
| *(Line Chart)* | *(Bar Chart)* |

<br>

| Cluster and Day-Part Performance | Late Orders by Bottleneck |
| :---: | :---: |
| *(Heat Map)* | *(Pie Chart)* |

<br>

| FILTERS | Week | City | Store | Category | Day Part |
| :--- | :---: | :---: | :---: | :---: | :---: |

### 7. Expected dashboard benefits
The proposed dashboard will help business users:
- Monitor important performance indicators.
- Identify differences in performance across business segments.
- Recognise trends and areas requiring attention.
- Compare results across selected time periods.
- Make informed decisions using data-based evidence.

Connection with H1 and H2 findings:

The H1 analysis identified different operational causes for the three major bottlenecks. Picking delays are the main issue in Andheri-Bandra West during Evening and Koramangala-HSR during Afternoon, whereas riding delays are the main issue in Whitefield-Marathahalli during Morning. The dashboard's heat map and operational performance indicators will help managers identify these problems and allocate resources accordingly.

The H2 analysis showed that Fresh Produce does not have lower overall compliance than other categories when the Koramangala-HSR Afternoon bottleneck is excluded. Both groups have 77.4% compliance. Therefore, the dashboard will help managers monitor category performance without incorrectly assuming that Fresh Produce is the cause of delivery delays across the entire business.

Overall, the dashboard will support data-driven decisions, improve delivery efficiency and help management monitor operational performance continuously.

# D3 — Prioritised fixes

## Introduction

Based on the diagnosis performed in Part D1, this section presents corrective actions that can help address the identified business problems. The recommendations are arranged according to their urgency, potential business impact and importance.

## 1. High-priority fixes
### Problem identified
The Andheri-Bandra West cluster during the Evening period has the most severe delivery-performance issue. Out of 294 orders, only 9.2% were delivered within 10 minutes, resulting in 267 late orders. The average picking time was 7.59 minutes, which is 3.73 minutes higher than the overall average picking time of 3.86 minutes.
### Recommended action
Increase picking capacity during evening peak hours by:
- Assigning additional staff to picking operations.
- Improving product arrangement and inventory availability.
- Preparing frequently ordered products in advance.
- Monitoring picking time during peak demand.
### Expected benefit
If compliance improves to the outside-bottleneck baseline of 84.0%, approximately 220 late orders could be avoided in this pattern.

## 2. Medium-priority fixes
### Problem identified
The Whitefield-Marathahalli cluster during the Morning period has poor delivery performance. Out of 151 orders, only 23.8% were delivered within 10 minutes, resulting in 115 late orders. The average riding time was 8.32 minutes, which is 2.92 minutes higher than the overall average riding time of 5.40 minutes.
### Recommended action
Improve rider availability and delivery efficiency by:
- Ensuring sufficient riders are available during morning peak hours.
- Assigning orders to nearby available riders.
- Optimising delivery routes.
- Monitoring rider waiting time and travel time.
### Expected benefit
If compliance improves to the outside-bottleneck baseline of 84.0%, approximately 91 late orders could be avoided in this pattern.

## 3. Low-priority fixes
### Problem identified
The Koramangala-HSR cluster during the Afternoon period has a delivery compliance rate of only 59.8% across 214 orders, resulting in 86 late orders. Fresh Produce is a particularly weak category, with only 8.5% compliance among its 71 orders. Its average picking time is 7.52 minutes.

### Recommended action
Improve Fresh Produce picking operations by:
- Separating and organising fresh produce inventory.
- Improving stock availability and product identification.
- Assigning trained staff to Fresh Produce orders.
- Monitoring category-wise picking time and compliance.

### Expected benefit
If the overall compliance of this cluster and day-part improves to the outside-bottleneck baseline of 84.0%, approximately 52 late orders could be avoided.

## 4. Summary of prioritised recommendations
| Priority | Problem | Recommended fix | Expected outcome |
|---|---|---|---|
| High | Andheri-Bandra West Evening has 9.2% compliance and 267 late orders, mainly due to picking delays. | Increase evening picking staff, improve inventory arrangement and prepare frequently ordered products. | Approximately 220 fewer late orders if compliance reaches 84.0%. |
| Medium | Whitefield-Marathahalli Morning has 23.8% compliance and 115 late orders, mainly due to riding delays. | Increase morning rider availability and optimise rider allocation and delivery routes. | Approximately 91 fewer late orders if compliance reaches 84.0%. |
| Low | Koramangala-HSR Afternoon has 59.8% compliance, with Fresh Produce showing particularly poor performance. | Improve Fresh Produce inventory organisation, picking processes and staff allocation. | Approximately 52 fewer late orders if compliance reaches 84.0%. |

## Final remarks
The analysis of the available business data provides a foundation for identifying performance-related issues and developing suitable corrective measures. The three identified bottleneck patterns account for 40.5% of all late orders, highlighting opportunities for targeted operational improvements.
The proposed dashboard and prioritised recommendations can support better monitoring, improve picking and delivery efficiency, and encourage informed business decisions. By implementing the recommended measures and regularly monitoring delivery compliance, the business can work towards reducing late deliveries and improving customer satisfaction.
 --- THE END--- 
