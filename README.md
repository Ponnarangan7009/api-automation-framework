# Python API Automation Framework

A Python-based API automation framework built using **Requests, Pytest and Python** to automate REST API testing.

The framework follows a modular architecture with reusable HTTP methods, pytest fixtures, external test data, parametrization and HTML reporting.

## 1. Project Overview

This project automates CRUD operations against the Restful Booker demo API.

The framework covers:

- GET – Retrieve booking information.
- POST – Create new bookings.
- PUT – Replace existing booking details.
- PATCH – Partially update booking details.
- DELETE – Remove bookings.
- Authentication – Generate and use authentication tokens.
- Negative testing – Validate invalid requests and error handling.
- Timeout handling – Handle request timeout exceptions.

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Requests | HTTP communication |
| Pytest | Test execution and assertions |
| Pytest HTML | HTML execution reports |
| JSON | External test data |
| Git | Version control |

## 3. Framework Architecture

```text
api-automation-framework/
│
├── clients/
│   └── api_client.py
│
├── config/
│   ├── __init__.py
│   └── config.py
│
├── tests/
│   ├── conftest.py
│   ├── test_get.py
│   ├── test_post.py
│   ├── test_put.py
│   ├── test_patch.py
│   └── test_delete.py
│
├── test_data/
│   └── booking_data.json
│
├── utils/
│
├── reports/
│
├── requirements.txt
├── pytest.ini
└── README.md
```

## 4. Key Framework Components

### Reusable API Client

The `APIClient` class provides a centralized implementation for HTTP communication.

Responsibilities:

- Base URL management.
- Reusable Requests session.
- Common request headers.
- Default request timeout.
- Individual request timeout overrides.
- Generic HTTP request handling.
- GET, POST, PUT, PATCH and DELETE methods.

### Pytest Fixtures

The `conftest.py` file manages reusable test fixtures.

Fixtures provide:

- Base URL configuration.
- Request timeout configuration.
- API client initialization.
- HTTP session lifecycle management.
- External JSON test data loading.

### External Test Data

Test data is maintained separately in `test_data/booking_data.json`.

This separates test logic from test data and allows multiple test scenarios to reuse the same datasets.

### Pytest Markers and Parametrization

The framework uses pytest markers to categorize tests:

- `smoke`
- `regression`
- `negative`
- `known_issue`

Parametrization allows the same test function to execute with multiple input combinations.

### HTML Reporting

The pytest-html plugin generates execution reports containing test results, execution duration and test status.

## 5. Environment Setup

Clone the repository:

```bash
git clone <repository-url>
cd api-automation-framework
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on macOS/Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 6. Execute Tests

Run the complete test suite:

```bash
python -m pytest -v
```

Run only smoke tests:

```bash
python -m pytest -v -m smoke
```

Run regression tests:

```bash
python -m pytest -v -m regression
```

Run negative tests:

```bash
python -m pytest -v -m negative
```

Exclude known issues:

```bash
python -m pytest -v -m "not known_issue"
```

## 7. Generate HTML Reports

Execute:

```bash
python -m pytest -v -m "not known_issue" --html=reports/report.html --self-contained-html
```

Open the generated report on macOS:

```bash
open reports/report.html
```

## 8. Test Execution Coverage

The framework currently covers:

| HTTP Method | Test Scenario | Status |
|---|---|---|
| GET | Retrieve all bookings | Implemented |
| GET | Retrieve bookings using query parameters | Implemented |
| GET | Invalid booking ID | Implemented |
| POST | Create booking | Implemented |
| PUT | Update complete booking | Implemented |
| PATCH | Partially update booking | Implemented |
| DELETE | Delete booking | Implemented |
| Authentication | Generate token | Implemented |
| Negative Testing | Invalid requests and timeout handling | Implemented |

## 9. Future Enhancements

Planned improvements:

- Centralized authentication management.
- Structured logging.
- Environment-based configuration.
- Jenkins CI/CD integration.
- Docker integration.
- Enhanced reporting and execution diagnostics.

## 10. API Reference

Demo API:

https://restful-booker.herokuapp.com

API Documentation:

https://restful-booker.herokuapp.com/apidoc/index.html

---

**Project:** Python API Automation Framework  
**Language:** Python  
**Testing Framework:** Pytest  
**HTTP Library:** Requests