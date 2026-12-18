CREATE TABLE customers(

    customer_id VARCHAR(10) PRIMARY KEY,

    name VARCHAR(100) NOT NULL,

--  NUMERIC(14,2) defines a database column that stores an exact number with up to 14 digits in total, where 2 of those digits are after the decimal point.
    annual_income NUMERIC(14, 2) NOT NULL
        CHECK (annual_income > 0),

    credit_score INTEGER NOT NULL
        CHECK (credit_score BETWEEN 300 AND 850),

    monthly_debt NUMERIC(14, 2) NOT NULL
        CHECK (monthly_debt >= 0)
);

CREATE TABLE loans(

    loan_id VARCHAR(10) PRIMARY KEY,

    customer_id VARCHAR(10) NOT NULL
        REFERENCES customers(customer_id),

    loan_type VARCHAR(30) NOT NULL,

    principal NUMERIC(14, 2) NOT NULL
        CHECK (principal > 0),

    outstanding_balance NUMERIC(14, 2) NOT NULL
        CHECK (outstanding_balance >= 0)

    interest_rate NUMERIC(5, 2) NOT NULL
        CHECK (interest_rate >= 0),

    monthly_payment NUMERIC(14, 2) NOT NULL
        CHECK (monthly_payment >= 0),

    status VARCHAR(20) NOT NULL
        CHECK (status IN ('ACTIVE', 'CLOSED'))
);

CREATE TABLE repayments(
--   BIGINT Equivalent to Java's Long. GENERATED ALWAYS AS IDENTITY : Database automatically generates the ID
    repayment_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
--  REFERENCES loans(loan_id) : Ensures that the associated loan exists
    loan_id VARCHAR(10) NOT NULL REFERENCES loans(loan_id),

    payment_date DATE NOT NULL,

    payment_amount NUMERIC(14, 2) NOT NULL CHECK (payment_amount > 0)
);

