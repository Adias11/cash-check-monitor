CREATE TABLE cash_checks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    service_centre TEXT,
    business_date TEXT,
    cash_amount REAL,
    atm_amount REAL,
    status TEXT,
    exception_flag TEXT,
    approval_status TEXT
);