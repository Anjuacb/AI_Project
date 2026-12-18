
--QUERY 1: Retrieve all customers

SELECT * FROM customers;

--QUERY 2 : Retrieve a specific customer

SELECT * FROM customers WHERE customer_id='C1001';

--Query 3 : Retrieve customer loan details

SELECT * FROM loans WHERE customer_id = 'C1001';

--Query 4 : Calculate total outstanding loan balance

SELECT SUM(outstanding_balance) AS outstanding_loan FROM loans WHERE customer_id = 'C1001';

--Query 5: Combine customer and loan information

SELECT
    c.customer_id,
    c.name,
    c.annual_income,
    c.credit_score,
    c.monthly_debt,
    COALESCE(
    --SQL's SUM() ignores NULL values. If there are no non-NULL values in the group, it returns NULL.
    --COALESCE() returns the first non-NULL value from its arguments.
    --SELECT COALESCE(NULL, 0); Returns 0 ,,, SELECT COALESCE(32500, 0); Returns 32500,,, SELECT COALESCE(NULL, NULL, 100); Returns 100
    --In our query, if SUM() returns NULL, we replace it with zero.
        SUM(l.outstanding_balance),0
    ) AS outstanding_loan

FROM customers c
--In our banking application, we want to retrieve customers even if they don't have any loans. That's why we use LEFT JOIN.
LEFT JOIN loans l ON c.customer_id =l.customer_id

--Why are we including all five customer columns in GROUP BY? Because we are combining an aggregate function (SUM) with regular columns in our SELECT statement.
--In PostgreSQL, since customer_id is our primary key, we could simplify this to: GROUP BY c.customer_id.
--However, we are explicitly including all five columns for clarity and broader SQL compatibility.
GROUP BY
    c.customer_id, C.name, C.annual_income,
    c.credit_score,c.monthly_debt

ORDER BY c.customer_id;

--Query 6 Retrieve customer repayment history
SELECT
    c.customer_id,
    c.name,
    l.loan_id,
    l.loan_type,
    r.payment_date,
    r.payment_amount

FROM customers c

INNER JOIN loans l ON c.customer_id = l.customer_id

--We are using INNER JOIN here because this particular query retrieves actual repayment transactions, not customers without repayments.
INNER JOIN repayments r ON l.loan_id = r.loan_id

WHERE c.customer_id = 'C1001'

ORDER BY r.payment_date;

--Query 7 Calculate total repayments by customer
SELECT
    c.customer_id,
    c.name,
    COALESCE(SUM(r.payment_amount),0) AS total_repayments

FROM customers c

LEFT JOIN loans l ON c.customer_id = l.customer_id

LEFT JOIN repayments r ON l.loan_id = r.loan_id

GROUP BY c.customer_id, c.name

ORDER BY c.customer_id;
