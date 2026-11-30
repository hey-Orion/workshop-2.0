## Day 1: SQL (Monday)

**Rules:** Try each question cold for 3 minutes before looking at anything. The hint ladder is (a) the name of the function, (b) the shape of the answer, (c) the full code. Mark each answer **cold**, **helped** or **code**. If you needed (c), retype it blank straight away. Dialect is Postgres, and strings use `'single quotes'`.

**Tables:**
- `orders(order_id, customer_id, order_date, amount, status)`
- `customers(customer_id, name, country)`
- `prices(ticker, trade_date, close)`

### A. Review (15 min): second pass on baseline misses
These are the same questions from Session 7 that you needed help or code on. No hints.
1. Get the statuses that have more than 10 orders.
2. Find the customers who have no orders.
3. Using a CTE, get the customers who have more than 3 orders.
4. For each customer, get their largest order using `ROW_NUMBER()`.
5. For each customer, get a running total of `amount` ordered by `order_date`.
6. For each ticker, get a 7-day moving average of `close`.

### B. Basic drills (20 min, 3 minutes each)
7. Get orders from `'2026-11-01'` onward with an amount over 200, newest first.
8. Get the average and the maximum `amount` per `customer_id`.
9. Get the 5 largest orders by `amount`.
10. Get customers from `'India'` or `'Germany'` whose name starts with `'A'`.
11. Get the number of orders per `country`.
12. Get the total `amount` per `status`, only for `'completed'` and `'refunded'`.

### C. Medium (40 min, about 12 minutes each)
13. For each customer, get the date of their first order, the date of their latest order, and the number of days between them.
14. For each country, get the customer with the highest total spend.
15. Get the orders that are above their own customer's average order amount.

### D. Discussion (10 min)
16. What's the difference between `ROW_NUMBER`, `RANK` and `DENSE_RANK`? Use the values 100, 100, 90 as an example. Two or three sentences, out loud first, then written.

### E. Log (5 min)
Send me your answers in one message, with each marked cold, helped or code. I'll grade them, update your error log, and set the review items that come due, then give you Day 2 (Python).

It's 4 AM, so do this when you're rested. Recall is the first thing a tired session loses, and a fresh 90 minutes will tell us more.