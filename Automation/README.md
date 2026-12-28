
# SauceDemo UI Automation Testing

An automated UI testing project for the SauceDemo e-commerce application using **Playwright, Python, and pytest**. This project follows the Page Object Model (POM) design pattern to create maintainable and reusable automated tests.

## Project Overview

This project automates critical user workflows and validates application behavior through browser-based testing.

**Application:** https://www.saucedemo.com/

**Testing Framework:** Playwright  
**Programming Language:** Python  
**Test Runner:** pytest  
**Browser:** Firefox  
**Design Pattern:** Page Object Model (POM)  
**Reporting:** pytest-html  

## Automated Test Coverage

The project contains 8 automated UI test cases across three functional areas.

### 1. Login Testing

| Test Case | Description |
|---|---|
| Valid Login | Verify login with valid credentials |
| Invalid Login | Verify login rejection with invalid credentials |
| Empty Username | Verify validation when username is missing |
| Empty Password | Verify validation when password is missing |

### 2. Cart Testing

| Test Case | Description |
|---|---|
| Add Product to Cart | Verify that a product can be added to the shopping cart |
| Remove Product from Cart | Verify that a product can be removed from the shopping cart |

### 3. Checkout Testing

| Test Case | Description |
|---|---|
| Successful Checkout | Verify the complete checkout workflow |
| Missing Customer Information | Verify validation when required customer information is missing |

## Project Structure

```text
Automation/
│
├── pages/
│   ├── __init__.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── test_login.py
│   ├── test_cart.py
│   └── test_checkout.py
│
├── Reports/
│   └── report.html
│
├── pytest.ini
├── requirements.txt
└── README.md
```

## Page Object Model

The Page Object Model design pattern separates page-specific locators and actions from test logic.

- `login_page.py` — Login page elements and authentication actions.
- `inventory_page.py` — Product selection and cart interactions.
- `cart_page.py` — Cart operations and checkout navigation.
- `checkout_page.py` — Customer information and checkout actions.

This structure improves code reusability, readability, and maintainability.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Rayean-Mahmud/SkillMe_Project_SauceDemo.git
cd SkillMe_Project_SauceDemo/Automation
```

### 2. Create a Virtual Environment (Optional)

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Playwright Browsers

```bash
playwright install
```

## Test Execution

Run the complete test suite using Firefox:

```bash
pytest --browser firefox
```

Run a specific test module:

```bash
pytest tests/test_login.py --browser firefox
```

Run a specific test case:

```bash
pytest tests/test_login.py::TestLogin::test_valid_login --browser firefox
```

## HTML Test Report

Generate a standalone HTML report:

```bash
pytest --browser firefox --html=Reports/report.html --self-contained-html
```

Open `Reports/report.html` in a browser to review individual test results and execution details.

## Test Execution Results

**Final Execution Summary**

| Metric | Result |
|---|---:|
| Total Test Cases | 8 |
| Passed | 8 |
| Failed | 0 |
| Skipped | 0 |
| Browser | Firefox |
| Execution Time | 29.29 seconds |

**Consistency Verification**

The complete test suite was executed three consecutive times with consistent results:

- Run 1: 8 passed, 0 failed
- Run 2: 8 passed, 0 failed
- Run 3: 8 passed, 0 failed

**Negative Test Demonstration**

A deliberately incorrect username and password were temporarily used in the valid-login test. The test correctly failed because the application did not navigate to the expected inventory page.

The original valid credentials were restored, and the test passed again.

## Testing Practices

- Page Object Model (POM)
- Playwright reliable locators
- Automatic waiting and assertions
- Positive and negative test scenarios
- URL and UI validation
- Repeated execution for consistency
- HTML test reporting

No fixed `time.sleep()` calls are used for browser-state synchronization.

## Known Warning

A `PytestRemovedIn10Warning` related to a session-scoped `base_url` fixture was observed during execution. It did not affect the test results and remains subject to investigation.

## Author

**Rayean Mahmud Arnob**

---

Part of the SauceDemo QA testing project, covering test planning, manual testing, bug reporting, regression tracking, and automated UI testing.
