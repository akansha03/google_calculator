Android Automation Framework
- Python + Appium + PyTest
- Page Object Model
- Android Emulator
- Google Calculator App
- HTML Reporting

Supports scalable automation and can be extended to real apps like Myntra.

---

## Running Tests with Pytest

### Run the entire test suite

```bash
pytest -v
```

Or, to also see printed output in the console:

```bash
pytest -v -s
```

### Run tests from a specific file (class/module)

Example: run only the mixed operations tests:

```bash
pytest tests/test_calculator_mixed_operations.py -v
```

Example: run only smoke tests:

```bash
pytest tests/test_calculator_smoke.py -v
```

### Run a specific test function

Use the `file::test_name` syntax:

```bash
pytest tests/test_calculator_mixed_operations.py::test_mixed_operations_precedence -v
```

Replace `test_mixed_operations_precedence` with any test function name you want to run.

### Run tests and generate HTML report

This project is configured with `pytest-html` style reporting (check `requirements` if needed).

Run the full suite and generate an HTML report:

```bash
pytest -v --html=reports/report.html --self-contained-html
```

After the run, open `reports/report.html` in a browser to view the detailed test report.