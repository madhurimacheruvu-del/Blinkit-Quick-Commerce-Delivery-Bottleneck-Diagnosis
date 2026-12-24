from generate_data import build_dataset
data = build_dataset()

# ------------------------------------------------------------
# Part B - Python analysis of the generated order dataset
# Core Python only: no third-party libraries.
# ------------------------------------------------------------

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
