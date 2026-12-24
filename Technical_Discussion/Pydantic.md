**Basic**

1. What is Pydantic, and why use it in a data pipeline?
2. How do you define a model with `BaseModel`?
3. How do required, optional and nullable fields differ?
4. How does type coercion work, and what does strict mode change?
5. How do you handle a `ValidationError`?
6. How do you add constraints using `Field`?
7. How do Pydantic models differ from dataclasses and `TypedDict`?

**Intermediate**

8. How do `field_validator` and `model_validator` differ?
9. How do `before` and `after` validators differ?
10. How would you validate nested JSON?
11. How do `model_validate` and `model_validate_json` differ?
12. How do `model_dump` and `model_dump_json` work?
13. How do you use aliases when source column names differ from yours?
14. How do you reject or allow extra fields using `ConfigDict`?
15. How do you load configuration and secrets with `pydantic-settings`?

**Advanced**

16. What changed between Pydantic v1 and v2?
17. When would you use `TypeAdapter` or discriminated unions?
18. How would you validate millions of records efficiently?
19. How would you quarantine invalid records without failing the whole pipeline?
20. How would you handle schema changes in an upstream API?