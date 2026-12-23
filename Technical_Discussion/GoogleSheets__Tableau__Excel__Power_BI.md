# Excel

**Basics**
1. What are cell references (relative, absolute, mixed)? When do you use `$`?
2. Difference between a formula and a function?
3. How do you freeze panes, sort and filter data?
4. How do you remove duplicates, and what are the risks?
5. What is a named range?
6. What is Text to Columns? What do `CONCAT`, `LEFT`, `RIGHT`, `MID`, `TRIM`, `LEN` do?

**Lookups and logic**
7. VLOOKUP vs XLOOKUP vs INDEX-MATCH?
8. Why does VLOOKUP fail with `#N/A`? How do you fix it?
9. What does `IFERROR` do?
10. How do you write a nested `IF`? What is `IFS`?
11. What do `AND` and `OR` do inside `IF`?

**Aggregation**
12. `SUMIF` vs `SUMIFS`, `COUNTIF` vs `COUNTIFS`, `AVERAGEIF`.
13. How do you count unique values?
14. How do you find the top 5 values? (`LARGE`, `SORT`, `FILTER`)

**Pivot tables and charts**
15. What is a pivot table? When do you use one?
16. Rows vs columns vs values vs filters?
17. What are slicers? What is a calculated field?
18. How do you refresh a pivot, and why doesn't it update automatically?
19. How do you group dates by month or year?
20. Which chart would you use to show a trend? A comparison? A share of total?

**Data cleaning and analysis**
21. How do you handle blanks, errors and inconsistent text?
22. What is conditional formatting? Give a use case.
23. What is data validation (dropdowns)?
24. What are Power Query and the Data Analysis ToolPak (idea only)?
25. What are macros and VBA (idea only)?

**Scenarios**
26. "You get a messy sales file. How do you clean and summarize it?"
27. "Build a monthly sales summary by region from raw data."
28. "Find duplicate customers across two sheets."
29. "A report shows wrong totals. How do you find the cause?"


# Google Sheets

1. Excel vs Google Sheets: key differences?
2. How do you share and control access to a sheet?
3. What are version history and comments for?
4. What does `IMPORTRANGE` do?
5. What do `QUERY`, `FILTER`, `UNIQUE` and `SORT` do?
6. What is `ARRAYFORMULA`?
7. How do you use `VLOOKUP`/`XLOOKUP` and `SUMIFS` in Sheets?
8. What is `GOOGLEFINANCE` (idea only)?
9. How do you build a pivot table and a chart?
10. What are data validation and conditional formatting for?
11. How do you connect Sheets to other data (Apps Script, connected sheets, BigQuery)? (idea only)
12. When would you choose Sheets over Excel?


# Power BI

**Basics**
1. What is Power BI? What are Desktop, Service and Mobile?
2. What are datasets, reports and dashboards?
3. What is Power Query? What is ETL in Power BI?
4. Import vs DirectQuery vs Live connection?

**Data modelling**
5. What is a star schema? Fact vs dimension tables?
6. What are relationships? One-to-many vs many-to-many? What is cross-filter direction?
7. Why avoid many-to-many relationships?
8. What is a date table, and why do you need one?

**DAX**
9. What is DAX?
10. Measure vs calculated column?
11. What do `SUM`, `COUNT`, `DISTINCTCOUNT`, `AVERAGE` do?
12. What does `CALCULATE` do? Give an example.
13. What are `FILTER`, `ALL`, `SUMX` (idea)?
14. What are time-intelligence functions (`TOTALYTD`, `SAMEPERIODLASTYEAR`)?
15. What is row context vs filter context?

**Visuals and reports**
16. How do you choose a visual (bar, line, map, table, card)?
17. What are slicers, filters, drill-down and drill-through?
18. What are bookmarks and tooltips?
19. How do you make a dashboard readable for a business user?

**Service and sharing**
20. How do you publish and share a report? What are workspaces?
21. What is scheduled refresh? What is a gateway?
22. What is row-level security (RLS)?

**Scenarios**
23. "Build a sales dashboard from this data. Which visuals and measures?"
24. "A number on the dashboard doesn't match the source. How do you debug it?"
25. "The report is slow. What do you do?"


# Tableau

**Basics**
1. What is Tableau? Desktop, Server, Cloud and Public?
2. What is a workbook, a worksheet, a dashboard and a story?
3. Live vs extract connections?

**Concepts**
4. Dimensions vs measures?
5. Discrete (blue) vs continuous (green) fields?
6. What are joins, unions, blends and relationships?
7. Join vs blend?

**Calculations**
8. What are calculated fields?
9. What are table calculations?
10. What are LOD expressions (`FIXED`, `INCLUDE`, `EXCLUDE`)? Give an example.
11. What are parameters? What are sets and groups?

**Visuals and dashboards**
12. How do you choose a chart type?
13. What are filters (extract, data source, context, dimension, measure)? What is the order of operations?
14. What are dashboard actions (filter, highlight, URL)?
15. How do you make a dashboard interactive and readable?

**Sharing**
16. How do you publish to Tableau Server or Cloud?
17. What is an extract refresh?

**Scenarios**
18. "Build a dashboard showing sales by region and trend over time."
19. "Show each customer's contribution to total sales" (a LOD or percent-of-total question).
20. "The dashboard is slow. What do you do?"


# Across all four
1. Excel vs Power BI vs Tableau: when do you use each?
2. How do you decide what to show on a dashboard?
3. How do you check that a dashboard's numbers are correct?
4. How do you explain a dashboard to a non-technical manager?
5. Which tools have you used, and how comfortable are you with each?

**Priority:** Excel and Power BI first, then Tableau and Google Sheets. Learn Tableau only if a posting asks for it, since Power BI is more common in India. For tools you haven't used, say so honestly, and show you understand the concept (for example, a measure is calculated at query time, a calculated column is stored in the table).