# Test tags: Python (pytest)

Write one marker for each requirement that the test verifies.

Register the marker once, in `pytest.ini` or `pyproject.toml`:

```ini
[pytest]
markers =
    req(id): requirement that the test verifies
```

Tag the test with the id as the marker argument:

```python
@pytest.mark.req("req:outbox/F1.2")
def test_send_rejects_when_no_transaction_active():
    ...
```

`pytest -m req` runs all tagged tests. pytest cannot select tests by the marker argument. To run
the tests of one requirement, select their files:

```bash
pytest $(grep -rl "req:outbox/F1.2" tests)
```
