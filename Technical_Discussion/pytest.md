**Basic**

1. What is pytest, and how does it differ from `unittest`?
2. How does pytest discover test files and functions?
3. How do you write a simple test using `assert`?
4. How do you run one file, one test or tests matching a keyword?
5. How do you test that a function raises an exception?
6. How do you compare floating-point values with `pytest.approx`?
7. How do unit, integration and end-to-end tests differ?

**Intermediate**

8. What are fixtures, and why use them?
9. How do fixture scopes such as `function`, `module` and `session` differ?
10. How does `yield` handle setup and teardown in a fixture?
11. What is `conftest.py` used for?
12. How does `@pytest.mark.parametrize` work?
13. How do `skip`, `xfail` and custom markers differ?
14. How do you use `tmp_path`, `capsys` and `caplog`?
15. How do `monkeypatch` and `unittest.mock` differ?

**Advanced**

16. How would you mock an external API or database call?
17. How would you test a pandas transformation, including schema and edge cases?
18. How would you test that an ETL pipeline is idempotent?
19. How would you run tests and enforce coverage in a GitHub Actions pipeline?
20. How would you find and fix a flaky or slow test?