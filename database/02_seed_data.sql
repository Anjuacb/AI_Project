INSERT INTO customers (
    customer_id,
    name,
    annual_income,
    credit_score,
    monthly_debt
)
VALUES
    ('C1001', 'Anju', 96000, 742, 2240),
    ('C1002', 'Pavu', 72000, 710, 1800),
    ('C1003', 'Alex', 120000, 780, 0)

INSERT INTO loans(
    loan_id,
    customer_id,
    loan_type,
    principal,
    outstanding_balance,
    interest_rate,
    monthly_payment,
    status
)
VALUES
    ('L1001', 'C1001', 'AUTO', 35000, 25000, 5.90, 740, 'ACTIVE'),

    ('L1002', 'C1001', 'PERSONAL', 10000, 7500, 9.50, 300, 'ACTIVE'),

    ('L1003', 'C1002', 'AUTO', 25000, 18000, 6.20, 550, 'ACTIVE')

INSERT INTO repayments(
    loan_id,
    payment_date,
    payment_amount
)
VALUES
    ('L1001', '2026-10-05', 740),
    ('L1001', '2026-11-05', 740),
    ('L1002', '2026-11-10', 300),
    ('L1003', '2026-10-15', 550),
    ('L1003', '2026-11-15', 550);
