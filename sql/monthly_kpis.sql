SELECT DATE_TRUNC(order_date, MONTH) AS month,
       region, COUNT(*) AS orders, SUM(amount_cents) AS revenue_cents
FROM `portfolio.orders`
GROUP BY month, region
ORDER BY month, region;
