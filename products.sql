SELECT product,
       COUNT(*) AS orders,
       SUM(qty * price) AS gross,
       SUM(CASE WHEN status = 'Returned' THEN qty * price ELSE 0 END) AS refunds,
       SUM(CASE WHEN status = 'Kept' THEN qty * price ELSE 0 END) AS net,
       ROUND(100.0 * SUM(CASE WHEN status = 'Returned' THEN 1 ELSE 0 END)
             / COUNT(*), 1) AS return_pct
FROM orders
GROUP BY product
ORDER BY net DESC;
