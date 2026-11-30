# Skills and Practice Questions (Data Engineer / Data Analyst interviews)

**Priority tags**
- **Core**: asked in nearly every interview
- **Important**: asked often
- **Nice**: depends on the role or company

Tables used in the SQL/Pandas questions:
`orders(order_id, customer_id, order_date, amount, status)`,
`customers(customer_id, name, country)`,
`prices(ticker, trade_date, close)`

---

# Part 1: Coding skills (16)

### 1. SQL basics (Core)
1. Get the customers from `'Germany'`, sorted by name.
2. For each `status`, get the number of orders and the total amount.
3. Get the statuses that have more than 10 orders.
4. Get orders with an amount between 50 and 200 and a status that is not `'cancelled'`.
5. Count the distinct customers who placed at least one order.

### 2. SQL joins (Core)
1. Get each customer's name with their total order amount, showing `0` for customers with no orders.
2. Find the customers who have no orders.
3. Get the total amount per country.
4. Given `employees(id, name, manager_id)`, list each employee with their manager's name (self join).
5. Find orders whose `customer_id` has no matching customer (orphan rows).

### 3. SQL window functions (Core)
1. Get the top 3 salaries per department.
2. Get a running total of `amount` per customer, ordered by date.
3. Get the month-over-month revenue change using `LAG`.
4. Get a 7-day moving average of `close` per ticker.
5. Keep only the latest row per `order_id` (deduplicate).

### 4. SQL advanced patterns (Important)
1. Find users who logged in on 3 or more consecutive days (gaps and islands).
2. Get the second-highest salary.
3. Retention: what share of users came back 7 days after signing up?
4. Find customers whose total spending is above the average for their country.
5. Pivot `status` values into columns using `CASE WHEN` and conditional aggregation.

### 5. Python data structures (Core)
1. Count orders per `status` with a plain dict, then with `Counter`.
2. Group orders by `customer_id` using `defaultdict(list)`.
3. Sort a list of dicts by `amount`, highest first.
4. Build `{id: amount}` with a dict comprehension.
5. Find the items that are in list A but not in list B, using sets.

### 6. Python files, strings, JSON and CSV (Core)
1. Read `orders.json` and write it back with `indent=2`.
2. Read `orders.csv` with `csv.DictReader` and convert `amount` to a float.
3. Parse log lines like `"2026-11-30 ERROR db timeout"` into dicts.
4. Normalize ticker strings (strip, uppercase) and find duplicates ignoring case.
5. Flatten a nested dict into dotted keys, such as `{"a": {"b": 1}}` into `{"a.b": 1}`.

### 7. Python functions, errors, generators and classes (Core)
1. Write `safe_float(value)` that returns `None` when the value can't be converted.
2. Write a generator `read_batches(items, size)` that yields chunks.
3. Write a `retry(max_attempts)` decorator.
4. Write an `Order` dataclass with an `is_large()` method.
5. Explain and fix `def add(item, bucket=[])`.

### 8. Python algorithm basics (Important)
1. Two-sum: return the indexes of two numbers that add up to a target.
2. Check whether two strings are anagrams.
3. Remove duplicates from a list while keeping the order.
4. Check whether a string of brackets is valid.
5. Merge overlapping intervals.

### 9. Pandas selection and cleaning (Core)
1. Filter `amount > 100` and `status == "completed"`, then select two columns with `.loc`.
2. Fill missing `amount` with 0 and drop rows with a missing `customer_id`.
3. Convert `order_date` to datetime and add a `month` column.
4. Drop duplicate `order_id` rows, keeping the last.
5. Rename a column and change the dtype of `amount` to float.

### 10. Pandas aggregation, joins and time series (Core)
1. Get the total and average `amount` per customer.
2. Get the top 5 customers by total spend.
3. Left-merge `orders` with `customers`, then get the total per country.
4. Compute the daily percent change of `close` per ticker.
5. Compute a 7-day rolling mean of `close` per ticker.

### 11. APIs with requests (Important)
1. Make a GET request with `params`, `headers` and a `timeout`, and raise on error status codes.
2. Handle `Timeout` and `HTTPError` separately.
3. Retry a request with exponential backoff.
4. Paginate until `next_page` is `None`.
5. Handle a 429 response using the `Retry-After` header.

### 12. Validation with Pydantic (Important)
1. Define a model with typed fields and constraints (`Field(gt=0)`).
2. Validate a dict and catch `ValidationError`.
3. Write a `field_validator` that uppercases a ticker.
4. Write a `model_validator` that checks `high >= low`.
5. Split a batch of raw dicts into valid models and invalid items.

### 13. Testing with pytest (Important)
1. Test a function with `@pytest.mark.parametrize`.
2. Assert that an exception is raised with `pytest.raises`.
3. Write a fixture that returns sample data.
4. Mock `requests.get` and test a function that calls it.
5. Use `monkeypatch` to set and remove an environment variable.

### 14. Databases from Python: SQLAlchemy and psycopg2 (Important)
1. Create an engine and run a parameterized query.
2. Insert many rows in one call.
3. Write an upsert using `ON CONFLICT`.
4. Read a table with `pd.read_sql` and write with `to_sql`.
5. Run a write inside a transaction and roll back on error.

### 15. PySpark basics (Important; not in your plan yet)
1. Read a CSV or Parquet file and print the schema.
2. Filter, select, and `groupBy().agg()`.
3. Join two DataFrames.
4. Use a window function (`lag` or `rank`) per group.
5. Write partitioned Parquet, and explain why you'd partition.

### 16. Git, Bash and Linux basics (Nice)
1. What is the difference between `merge` and `rebase`?
2. How do you undo the last commit (`reset` vs `revert`)?
3. Count how often each error appears in a log with `grep`, `sort` and `uniq -c`.
4. Write a cron expression that runs every day at 02:00.
5. How do environment variables and file permissions (`chmod`) work?

---

# Part 2: Discussion skills (13)

### 1. Pipeline concepts (Core)
1. What is the difference between ETL and ELT?
2. What does idempotent mean, and how do you make a load idempotent?
3. Full load vs incremental load: how do you track what's new?
4. Batch vs streaming: when would you use each?
5. How do you handle late data, duplicates and backfills?

### 2. Medallion architecture and warehouse modeling (Core)
1. What are Bronze, Silver and Gold, and why use them?
2. What is a star schema, and what are facts and dimensions?
3. What is the difference between SCD Type 1 and Type 2?
4. Normalization vs denormalization: which do warehouses prefer, and why?
5. Primary key vs foreign key, and surrogate vs natural keys.

### 3. Airflow and orchestration (Core)
1. What is a DAG? Explain "directed" and "acyclic".
2. What is the difference between a task and an operator, and what are XComs good and bad for?
3. How do schedules, retries, catchup and backfills work?
4. How do you handle failures and alerts?
5. Why use Airflow instead of cron?

### 4. dbt and analytics engineering (Important)
1. What is dbt, and where does it sit in your pipeline?
2. What is the difference between `source()` and `ref()`, and staging vs marts?
3. What are dbt tests? How did you handle the null `close` rows?
4. View vs table vs incremental models: when do you use each?
5. What are snapshots and documentation used for?

### 5. Docker and CI/CD (Important)
1. What is the difference between an image and a container?
2. What are Docker Compose, bind mounts and volumes?
3. What does your GitHub Actions workflow do?
4. How do you keep secrets out of git and images?
5. How do dev and prod configs differ?

### 6. Cloud and storage (Important)
1. BigQuery: partitioning vs clustering, and how is it billed?
2. What are service accounts and IAM roles (for example, Job User)?
3. Parquet vs CSV vs JSON: when to use each?
4. Data lake vs data warehouse.
5. What role does object storage (GCS or S3) play in a pipeline?

### 7. Data quality and observability (Core)
1. Where do you validate data: Pydantic at ingestion, dbt tests downstream?
2. What data checks would you add (nulls, duplicates, freshness, volume)?
3. How do you detect and alert on silent failures?
4. Logging vs monitoring: what does Sentry do for you?
5. What do you do with bad records: quarantine or drop?

### 8. Databases and SQL performance (Important)
1. OLTP vs OLAP.
2. How do indexes help, and what do they cost?
3. How do you read an `EXPLAIN` plan?
4. What does ACID mean?
5. How do partitioning and join order affect query speed?

### 9. Pipeline system design (Core)
1. Design a daily pipeline from a REST API into a warehouse.
2. How would your design change with 100x more data?
3. Design a near-real-time dashboard feed.
4. How do you handle upstream schema changes?
5. How do you make it recoverable and cheap?

### 10. Your project walkthrough: Dataflow-Sentinel (Core)
1. Give a 2-minute overview.
2. Describe the hardest bug you hit and how you fixed it.
3. Why Postgres and BigQuery both?
4. What would you do differently or improve?
5. How do you know the pipeline is correct?

### 11. Statistics and analytics (Important for analyst roles)
1. Mean vs median: when do you use each?
2. How would you design an A/B test, and what does a p-value mean?
3. Correlation vs causation.
4. Define retention, churn and a conversion funnel.
5. A key metric dropped 10% overnight: how do you investigate?

### 12. Spark and big-data concepts (Important)
1. What is Spark, and what are partitions and shuffles?
2. What is lazy evaluation, and what is the difference between a transformation and an action?
3. `repartition` vs `coalesce`.
4. Why is Parquet good for analytics (columnar storage, predicate pushdown)?
5. What is data skew, and how do you fix it?

### 13. Behavioral and career (Core)
1. Tell me about yourself (the self-taught path).
2. Why data engineering?
3. You have no degree or work experience: how do you learn and prove yourself?
4. Work authorization, availability, and contract vs employee.
5. Salary expectations, and where do you see yourself in 3 years?