SELECT
    ping_timestamp::DATE AS ping_date,
    courier_id,

    COUNT(*) AS total_gps_pings,
    COUNT(DISTINCT order_id) AS referenced_orders,
    AVG(speed_kmh) AS avg_speed_kmh,
    AVG(accuracy_m) AS avg_gps_accuracy_m,
    MIN(battery_pct) AS minimum_battery_pct,

    AVG(
        DATEDIFF(
            'second', ping_timestamp, received_at
        )
    ) AS avg_reporting_delay_seconds

FROM {{ ref('stg_driver_gps_pings') }}

GROUP BY
    ping_timestamp::DATE,
    courier_id