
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

