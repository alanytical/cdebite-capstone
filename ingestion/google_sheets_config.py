import os


SPREADSHEETS = {
    "courier_shifts_incentives": os.environ["SHIFTS_SPREADSHEET_ID"],
    "marketing_campaigns_promos": os.environ["PROMOS_SPREADSHEET_ID"],
    "restaurant_commission_contracts": os.environ["CONTRACTS_SPREADSHEET_ID"],
    "support_refunds_disputes": os.environ["REFUNDS_SPREADSHEET_ID"],
}