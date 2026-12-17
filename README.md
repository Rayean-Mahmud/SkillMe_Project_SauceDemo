# SauceDemo – SkillMe QA Project

Manual functional testing and a Selenium automation suite for the core purchase flow of [SauceDemo](https://www.saucedemo.com/), a public demo e-commerce site built for QA practice.

## Overview

| | |
|---|---|
| **Application under test** | https://www.saucedemo.com/ |
| **Core flow** | Login → inventory → add to cart → checkout → order confirmation |
| **Testing type** | Manual black-box functional testing, plus basic selenium automation |
| **Test cases** | 24 (4 happy path, 8 edge, 9 negative, 3 accessilbility) |
| **Result** | 19 passed, 5 failed, 0 blocked (79.2% pass rate) |
| **Bugs reported** | 5 |
| **Environment** | Windows 11, Firefox (Version 162.0 (64-bit)) |

## Repository contents

In the Test-Documentation directory the Excel workbook has five sheets:

| Sheet | Contents |
|---|---|
| **Test Plan** | Scope, out-of-scope items, environment, test accounts, entry/exit criteria, priority and pass/fail definitions |
| **Test Cases** | 24 cases with preconditions, steps, test data, expected result and priority |
| **Test Execution** | Actual result and Pass/Fail status for every case |
| **Bug Reports** | Detailed reports for each confirmed failure |
| **Summary** | Totals, pass rate and risk assessment |

## Scope

**In scope:** login and authentication, inventory display, product sorting, add/remove cart items, cart verification, checkout validation, order overview, order completion.

**Out of scope:** API, database, performance/load, security penetration, payment gateway, mobile app and cross-browser testing.

Test data is limited to the public demo credentials and synthetic customer details. No personal or payment information was used.

## Method

1. Defined the scope and wrote the test plan.
2. Wrote the preconditions, steps and expected result for each case **before** execution, to avoid bias toward whatever the app happened to do.
3. Ran every case manually and recorded the actual result.
4. Re-checked each failure against reasonable intended behavior and reproduced it before logging it as a bug.
5. Automated critical user workflows using Selenium WebDriver.

## Results summary

| Total | Passed | Failed | Blocked | Not run |
|:---:|:---:|:---:|:---:|:---:|
| 24 | 19 | 5 | 0 | 0 |

### Bugs found

| ID | Test case | Title | Severity | Priority |
|---|---|---|---|---|
| BUG-001 | TC-019 | Login validation error message is partially clipped | Low | Medium |
| BUG-002 | TC-020 | Clear (×) icons do not clear the username and password fields | Medium | Medium |
| BUG-003 | TC-021 | Remove button does not remove the product from the cart (`error_user`) | High | High |
| BUG-004 | TC-023 | Keyboard focus indicator is not visible on interactive elements | Medium | High |
| BUG-005 | TC-024 | Login error close (×) button does not respond to keyboard activation | Medium | Medium |

Full steps, expected and actual results are in the **Bug Reports** sheet.

### Risk assessment

The Login and Shopping Cart modules need the most further investigation. Login issues (clipped error text, non-functional dismiss and clear icons) affect usability and accessibility. The cart issue, where Remove does not remove the item, could lead to incorrect cart contents and orders.

### Notes on the findings

- BUG-003 was found using `error_user`, one of SauceDemo's intentionally faulty accounts. It confirms the defect exists for that account, but it is not evidence of a flaw in the standard flow.
- BUG-004 and BUG-005 are accessibility findings from keyboard-only navigation.

## Automation suite
- Automated valid login and successful checkout scenarios.
- Used Python, Selenium WebDriver, and Firefox.
- Used Python unittest for test execution.
  
## Author
Rayean Mahmud Arnob
