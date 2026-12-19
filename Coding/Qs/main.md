The list below comes from how these interviews usually run. It varies by company, so check it against 10 or so of your target job postings (count which tools appear most). I haven't pulled live data.

## 1. What you'll be asked

| Area | Tools | Asked as live code? |
|---|---|---|
| **SQL** | Joins, aggregates, CTEs, window functions, dedupe, top-N per group, date logic | Yes, in almost every interview |
| **Python (core)** | Lists, dicts, comprehensions, `Counter`/`defaultdict`, file I/O (`json`, `csv`), generators, error handling, classes/dataclasses | Yes |
| **Pandas** | `groupby`, `merge`, cleaning, dates, `pct_change`/`rolling` | Often, especially for analyst and junior DE roles |
| **PySpark** | DataFrame API, `groupBy`, joins, window functions, partitioning | Often at mid-level DE roles and larger companies. **This isn't in your plan yet.** |
| **Airflow, dbt, Docker, Git, CI/CD** | DAGs, XComs, idempotency, backfills, dbt tests and incremental models | Mostly discussion, not code |
| **Warehouse and modeling** | Star schema, SCDs, partitioning, BigQuery/Redshift/Snowflake concepts, Parquet vs CSV | Discussion |
| **Cloud** | GCP (BigQuery, GCS), AWS (S3, Glue, Redshift), or Azure | Discussion |
| **Streaming** | Kafka basics | Discussion, at some companies |
| **Requests, Pydantic, SQLAlchemy, pytest** | API ingestion, validation, DB access, tests | Rarely coded blind. They come up when you explain your project, and you should be able to write the basic forms. |

**For data analyst roles, add:**
- SQL with business questions: retention, funnels, cohorts, month-over-month growth, top-N per group
- Excel or Sheets: pivots, `XLOOKUP`, formulas
- A BI tool: Tableau, Power BI (with basic DAX) or Looker
- Statistics: mean vs median, A/B tests, p-values, confidence intervals, sampling bias
- Pandas, plus basic charts with Matplotlib or Seaborn

**For Analytics Engineer / BI Engineer / ETL Developer roles:** SQL and dbt (AE), SQL and a BI tool (BI), and SQL and Python plus ETL tools like SSIS or Talend (ETL).

**What this means for you:** the three that decide interviews are **SQL, Python and Pandas**. Your other four libraries matter, but mainly as things you can explain from your own project. Two gaps are missing from your plan: **PySpark** (at least the basics) and **statistics/Excel/BI** if you apply to analyst roles.

## 2. What level of code

For junior and entry-level roles, expect **medium SQL, easy-to-medium Python, and Pandas cleaning tasks**, in 20 to 40 minutes on a shared editor (CoderPad, HackerRank, DataLemur). Most DE roles don't test heavy algorithms like graphs or dynamic programming, though some big-tech ones do. Many companies also give a **take-home**, such as building a small ETL pipeline, and a **discussion round** on pipeline design.

**SQL: top N per group**
```sql
SELECT * FROM (
  SELECT dept, name, salary,
         DENSE_RANK() OVER (PARTITION BY dept ORDER BY salary DESC) AS rnk
  FROM employees
) t
WHERE rnk <= 3;
```

**SQL: deduplicate, keeping the latest row**
```sql
SELECT * FROM (
  SELECT *, ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY updated_at DESC) AS rn
  FROM orders_raw
) t
WHERE rn = 1;
```

**SQL: month-over-month change**
```sql
WITH m AS (
  SELECT date_trunc('month', order_date) AS month, SUM(amount) AS rev
  FROM orders GROUP BY 1
)
SELECT month, rev, rev - LAG(rev) OVER (ORDER BY month) AS mom_change
FROM m;
```

**SQL: users with 3 or more consecutive login days (gaps and islands, a harder one)**
```sql
SELECT user_id FROM (
  SELECT user_id, login_date,
         login_date - (ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY login_date))::int AS grp
  FROM (SELECT DISTINCT user_id, login_date FROM logins) d
) t
GROUP BY user_id, grp
HAVING COUNT(*) >= 3;
```

**Python: top words, and two-sum**
```python
from collections import Counter

def top_words(text, n=3):
    return Counter(text.lower().split()).most_common(n)

def two_sum(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        if target - n in seen:
            return [seen[target - n], i]
        seen[n] = i
```

**Python: clean a batch, splitting valid and invalid records** (this is your Pydantic project, as a coding question)
```python
def split_records(rows):
    valid, invalid = [], []
    for r in rows:
        if r.get("close") is not None and r["close"] > 0:
            valid.append(r)
        else:
            invalid.append(r)
    return valid, invalid
```

**Pandas: monthly totals, and customers with more than one order in the last 30 days**
```python
df["order_date"] = pd.to_datetime(df["order_date"])
monthly = df.groupby(df["order_date"].dt.to_period("M"))["amount"].sum()

recent = df[df["order_date"] >= df["order_date"].max() - pd.Timedelta(days=30)]
repeat = recent.groupby("customer_id").size().loc[lambda s: s > 1]
```

**PySpark: daily return per ticker**
```python
from pyspark.sql import functions as F, Window
w = Window.partitionBy("ticker").orderBy("trade_date")
df = (df.withColumn("prev", F.lag("close").over(w))
        .withColumn("ret", (F.col("close") - F.col("prev")) / F.col("prev")))
```

Reference material at this level is already in your files: `Live_Coding_Round_Examples.md`, `Hard_Tier_Coding_Examples.md` and `Interview_Level_Coding_40.md`.

Do you have more questions before I build the assessment and the program?