## 1. Project deep dive (Dataflow Sentinel)
1. Walk me through the architecture, end to end.
2. Why did you choose a Bronze, Silver, Gold design?
3. Why Pydantic for validation? What happens to a record that fails?
4. Why Postgres for storage? Why not another database?
5. Why did you keep the dbt/BigQuery layer separate from the core pipeline?
6. How do you make a re-run safe (idempotency)?
7. How do you handle schema changes or bad data from the API?
8. Tell me about the 19 null close rows. How did you find and handle them?
9. How did you test the pipeline? What does 88% coverage cover?
10. How do you know when the pipeline fails? What does Sentry do?
11. What was the hardest bug you fixed?
12. What would you improve if you had more time?
13. How would it change if the data were 100 times bigger?

## 2. Core data engineering concepts
14. ETL vs ELT.
15. Star vs snowflake schema.
16. Fact vs dimension tables.
17. SCD types, and how you implement Type 2.
18. OLTP vs OLAP.
19. Data lake vs warehouse vs lakehouse.
20. Batch vs streaming.
21. Partitioning and indexing.
22. What is data quality? How do you measure and enforce it?
23. Incremental vs full loads.
24. What is data lineage?
25. Normalization vs denormalization.

## 3. Tools
**Airflow**
26. What is a DAG, a task and an operator?
27. What happens when a task fails? What are retries and `catchup`?
28. What are XComs?

**Docker**
29. Image vs container. What does Compose add?
30. What are volumes and ports for?

**CI/CD and Git**
31. How does your GitHub Actions pipeline work?
32. Merge vs rebase.

**dbt and BigQuery**
33. Staging vs mart models. What do dbt tests do?
34. Why partition a BigQuery table? How is it billed?

**PySpark**
35. What is lazy evaluation? What is a shuffle?
36. Why use Spark instead of pandas?

## 4. Design questions
37. "Design a daily pipeline from an API to a dashboard."
38. "How would you handle a pipeline that fails at night?"
39. "How would you make sure the numbers in a report are correct?"
40. "How would you load data from many sources into one warehouse?"

## 5. Honest-gap questions
41. "Have you worked with Spark, Kafka or the cloud in production?"
42. "What do you not know yet, and how are you learning it?"

