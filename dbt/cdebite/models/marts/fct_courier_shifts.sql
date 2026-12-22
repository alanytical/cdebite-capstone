SELECT
    shift_id,
    courier_id,
    city,
    vehicle_type,
    shift_start_ts,
    shift_end_ts,

    shift_start_ts::DATE AS shift_date,

    DATEDIFF(
        'second', shift_start_ts, shift_end_ts
    ) / 3600.0 AS shift_duration_hours,

    base_hourly_rate,
    peak_bonus_per_order,

    ROUND(
        (
            DATEDIFF(
                'second', shift_start_ts, shift_end_ts
            ) / 3600.0
        ) * base_hourly_rate,
        2
    ) AS estimated_base_compensation

FROM {{ ref('stg_courier_shifts_incentives') }}