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
-- C10(a)
SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT order_id) AS distinct_order_id,
    COUNT(DISTINCT store_id) AS distinct_store_id,
    COUNT(DISTINCT category_id) AS distinct_category_id,
    COUNT(DISTINCT order_hour) AS distinct_order_hour,
    COUNT(DISTINCT day_part) AS distinct_day_part
FROM orders;
-- C10(b)
CREATE INDEX idx_orders_store_hour
ON orders (store_id, order_hour);