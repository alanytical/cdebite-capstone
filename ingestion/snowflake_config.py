DATASETS = {
    "restaurants": "raw/postgres/restaurants.parquet",
    "users": "raw/postgres/users.parquet",
    "couriers": "raw/postgres/couriers.parquet",
    "orders": "raw/postgres/orders.parquet",
    "order_items": "raw/postgres/order_items.parquet",
    "payments": "raw/postgres/payments.parquet",

    "app_events": "raw/s3/app_events/",
    "driver_gps_pings": "raw/s3/driver_gps_pings/",

    "courier_shifts_incentives": (
        "raw/google_sheets/courier_shifts_incentives.parquet"
    ),
    "marketing_campaigns_promos": (
        "raw/google_sheets/marketing_campaigns_promos.parquet"
    ),
    "restaurant_commission_contracts": (
        "raw/google_sheets/restaurant_commission_contracts.parquet"
    ),
    "support_refunds_disputes": (
        "raw/google_sheets/support_refunds_disputes.parquet"
    )
}