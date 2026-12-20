# DATA ENGINEER (India)

## Discussion/Architecture Round

**10 non-tool-specific questions**
- ETL vs ELT
- Star vs snowflake schema
- SCD types (1, 2, 3)
- OLTP vs OLAP
- Data lake vs warehouse vs lakehouse
- Batch vs streaming
- Partitioning and indexing
- Data quality and validation
- Idempotency and incremental loads
- Dataflow Sentinel walkthrough

**High probability (have a real story ready)**
- Apache Airflow (DAGs, retries, scheduling)
- PySpark / Spark (lazy evaluation, shuffle, partitions)
- SQL design (normalization, keys, indexes)
- Docker / Docker Compose
- GitHub Actions (CI/CD)
- Git / GitHub
- BigQuery
- dbt
- Logging + Sentry
- One cloud platform (AWS or GCP): storage, compute, warehouse

**Moderate probability (one solid sentence)**
- Kafka
- Databricks / Delta Lake
- Snowflake basics
- Azure Data Factory
- Bash / Linux / shell
- Makefile
- YAML
- python-dotenv

**Low probability (surface-level only)**
- Networking and security basics
- Terraform / Kubernetes
- n8n

## Live Coding Round
1. **SQL (heaviest):** joins, `GROUP BY`/`HAVING`, window functions, CTEs, self joins, dedupe, Nth highest
2. **Python core:** strings, lists, dicts, sets, frequency counts, sorting, clean functions
3. **Easy DSA:** two pointers, stack and queue, recursion, binary search, Big-O
4. **Pandas:** `groupby`, `merge`, filtering, nulls, reshaping
5. **PySpark (hands-on):** DataFrame API, `groupBy`, joins, `withColumn`, window functions
6. **NumPy basics:** arrays, indexing, `where`, `reshape`, vectorization

**Supporting cast (3-5 working lines without freezing)**
- SQLAlchemy
- Requests
- Pydantic
- pytest

## Basics outside your resume (DE)
**SQL theory**
- WHERE vs HAVING
- INNER vs LEFT vs FULL JOIN
- UNION vs UNION ALL
- DELETE vs TRUNCATE vs DROP
- Primary vs foreign vs unique key
- Index: clustered vs non-clustered
- Normalization (1NF, 2NF, 3NF)
- ACID properties
- RANK vs DENSE_RANK vs ROW_NUMBER
- Subquery vs CTE

**Python basics**
- List vs tuple vs set vs dict
- Mutable vs immutable
- `*args` and `**kwargs`
- List comprehension
- Exceptions (`try`/`except`)
- Generators and decorators (basics)
- Shallow vs deep copy
- `is` vs `==`

**Other basics**
- Git: commit, branch, merge, rebase, pull request
- Linux: `ls`, `grep`, `cat`, `chmod`, `cron`
- Data formats: CSV vs JSON vs Parquet
- API basics: GET vs POST, status codes, JSON


# DATA ANALYST (India)

## Discussion round

**10 non-tool-specific questions**
- What is the data analysis process, step by step?
- How do you clean messy data?
- How do you handle missing values and outliers?
- Mean vs median, and when each is useful
- What are KPIs? Pick the right metric for X.
- Correlation vs causation
- What is A/B testing?
- How do you validate that a number is correct?
- How do you present insights to a non-technical person?
- Walk me through a project from question to insight.

**High probability**
- SQL (the main tool)
- Excel (formulas, pivot tables)
- Power BI or Tableau (dashboards, measures)
- Python / pandas
- Statistics basics
- Business case and metrics questions

**Moderate probability**
- dbt and BigQuery
- Data modelling basics (star schema)
- Google Sheets
- Data storytelling

**Low probability**
- Airflow, Docker, CI/CD
- Spark and big data tools

## Live Coding / Test Round
1. **SQL:** joins, `GROUP BY`, window functions, CTEs, date functions, `CASE WHEN`
2. **Excel (hands-on):** VLOOKUP/XLOOKUP, SUMIF/COUNTIF, IF, pivot tables, filter and sort
3. **Python/pandas:** `groupby`, `merge`, filtering, nulls, simple plots
4. **NumPy basics:** arrays, indexing, `where`, vectorization
5. **Power BI basics (hands-on):** import data, relationships, DAX measures (`SUM`, `CALCULATE`), one dashboard
6. **Python core and easy DSA:** strings, lists, dicts, frequency counts
7. **A case or dataset task:** "Find insights in this table"

## Basics outside your resume (DA)
**Statistics (MCQs and discussion)**
- Mean, median, mode, standard deviation
- Population vs sample
- p-value and significance
- Normal distribution
- Confidence interval (idea only)

**Excel and BI**
- VLOOKUP vs XLOOKUP
- Pivot table
- Measure vs calculated column (Power BI)
- Chart choice: bar, line, scatter, pie

**Business cases**
- "Sales dropped 10%. What do you do?"
- "How do you measure the success of a feature?"
- "Which metrics for an e-commerce app?"

# Removed from the list
- PyTorch (for machine learning roles only)

# Learning order
1. SQL and Python basics (the filters).
2. PySpark (data engineer) or Excel (data analyst).
3. NumPy basics, then Power BI basics (data analyst).
4. Easy DSA and the "basics outside your resume" lists.
5. Project story, core concepts, and your tools.