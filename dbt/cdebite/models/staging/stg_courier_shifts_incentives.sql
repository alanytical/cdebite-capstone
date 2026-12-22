SELECT
    TRIM(shift_id) AS shift_id,
    TRIM(courier_id) AS courier_id,
    INITCAP(TRIM(city)) AS city,
    LOWER(TRIM(vehicle_type)) AS vehicle_type,
    NULLIF(TRIM(shift_start_ts), '')::TIMESTAMP_NTZ AS shift_start_ts,
    NULLIF(TRIM(shift_end_ts), '')::TIMESTAMP_NTZ AS shift_end_ts,
    NULLIF(TRIM(base_hourly_rate), '')::NUMBER(10, 2) AS base_hourly_rate,
    NULLIF(TRIM(peak_bonus_per_order), '')::NUMBER(10, 2) AS peak_bonus_per_order

FROM {{ source('raw', 'courier_shifts_incentives') }}