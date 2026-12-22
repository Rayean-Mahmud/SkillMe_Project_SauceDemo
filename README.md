# SauceDemo – SkillMe QA Project

Manual functional testing, bug reporting, regression tracking and a Selenium automation suite for the core purchase flow of [SauceDemo](https://www.saucedemo.com/), a public demo e-commerce site built for QA practice.

## Overview

| | |
|---|---|
| **Application under test** | https://www.saucedemo.com/ |
| **Core flow** | Login → inventory → add to cart → checkout → order confirmation |
| **Testing type** | Manual black-box functional testing, bug reporting and regression tracking, plus basic Selenium automation |
| **Test cases** | 24 (4 happy path, 8 edge, 9 negative, 3 accessibility) |
| **Week 1 result** | 19 passed, 5 failed, 0 blocked (79.2% pass rate) |
| **Bugs documented** | 5 open: BUG-001 to BUG-005; 1 Won't Fix: BUG-006 |
| **Regression checklist** | 10 checks, about 15 minutes to run; baseline run RUN-01: 4 passed, 6 failed |
| **Environment** | Windows 11, Firefox (Version 162.0 (64-bit)) |

## Repository contents

### Week 1 – Test documentation

In the Test-Documentation directory the Excel workbook has five sheets:

| Sheet | Contents |
|---|---|
| **Test Plan** | Scope, out-of-scope items, environment, test accounts, entry/exit criteria, priority and pass/fail definitions |
| **Test Cases** | 24 cases with preconditions, steps, test data, expected result and priority |
| **Test Execution** | Actual result and Pass/Fail status for every case |
| **Bug Reports** | Detailed reports for each confirmed failure |
| **Summary** | Totals, pass rate and risk assessment |

### Week 2 – Bug reports and regression tracking

`Week_2_Bug_Reports_and_Regression_Tracking.xlsx` has seven sheets:

| Sheet | Contents |
|---|---|
| **Bug Reports** | Full reports for BUG-001 to BUG-006: environment, preconditions, numbered repro steps, expected and actual results, severity and priority each with a justification, evidence file, verification and status |
| **Bug Tracker** | One-row-per-bug tracker with severity, priority, evidence, verification, status (New / In Progress / Fixed / Won't Fix), owner and notes |
| **Minimal Repro** | The three highest-priority bugs reduced to the fewest steps that still reproduce the issue |
| **Regression Checklist** | 10 short checks covering the core flow and every reported bug, with estimated time |
| **Regression Execution** | Results of each regression run, with date, result, notes and tester |
| **Evidence Index** | Evidence filename, description and status for every bug |
| **Read Me** | Short guide to the workbook |

### Automation

`test_saucedemo.py` is the Selenium suite (see [Automation suite](#automation-suite)).

## Scope

**In scope:** login and authentication, inventory display, product sorting, add/remove cart items, cart verification, checkout validation, order overview, order completion.

**Out of scope:** API, database, performance/load, security penetration, payment gateway, mobile app and cross-browser testing.

Test data is limited to the public demo credentials and synthetic customer details. No personal or payment information was used.

## Method

### Week 1 – Functional testing

1. Defined the scope and wrote the test plan.
2. Wrote the preconditions, steps and expected result for each case **before** execution, to avoid bias toward whatever the app happened to do.
3. Ran every case manually and recorded the actual result.
4. Re-checked each failure against reasonable intended behavior and reproduced it before logging it as a bug.
5. Automated critical user workflows using Selenium WebDriver.

### Week 2 – Bug reporting and regression

1. Turned each Week 1 failure into a full bug report that someone unfamiliar with the app could reproduce on the first read.
2. Re-tested every bug and recorded the result in the Week 2 Verification column.
3. Assessed severity (impact of the defect) and priority (how soon it should be fixed) separately, with a one-line justification for each.
4. Attached one piece of evidence per bug (screenshot filenames are listed in the Evidence Index sheet).
5. Reduced the three highest-priority bugs to minimal reproduction steps.
6. Built a 10-check regression checklist and ran a baseline pass (RUN-01) against the current build.
7. Documented one finding (BUG-006) as Won't Fix with a justification.

## Results summary

### Week 1 test execution

| Total | Passed | Failed | Blocked | Not run |
|:---:|:---:|:---:|:---:|:---:|
| 24 | 19 | 5 | 0 | 0 |

### Bugs

Severity and priority below are the Week 2 assessments. Some values were refined from the Week 1 report once each bug was written up in full (for example BUG-001 severity Low → Medium, BUG-002 severity Medium → Low, BUG-005 priority Medium → High).

| ID | Test case | Title | Severity | Priority | Status |
|---|---|---|---|---|---|
| BUG-001 | TC-019 | Login validation error message is partially clipped | Medium | Medium | New |
| BUG-002 | TC-020 | Clear (×) icons do not clear the username and password fields | Low | Low | New |
| BUG-003 | TC-021 | Remove button does not remove the selected product from the cart (`error_user`) | High | High | New |
| BUG-004 | TC-023 | Keyboard focus indicator is not visible on interactive elements | Medium | High | New |
| BUG-005 | TC-024 | Login error close (×) button does not respond to keyboard activation | Medium | High | New |
| BUG-006 | N/A (exploratory) | Product images are not displayed on the checkout overview page | Low | Low | Won't Fix |

Full steps, expected and actual results are in the **Bug Reports** sheet.

### Severity vs priority

Severity and priority are assessed independently. BUG-004 and BUG-005 are the clearest cases where they differ:

- **BUG-004 and BUG-005 (Medium severity, High priority):** neither stops the page from working, but both create barriers for keyboard-only and low-vision users, so accessibility barriers warrant prompt attention.
- **BUG-002 (Low severity, Low priority):** the clear control is a convenience feature and users can delete the text manually.
- **BUG-003 (High severity, High priority):** a core cart operation fails and cart management is central to checkout.

### Minimal reproductions

| Rank | Bug | Minimal steps |
|:---:|---|---|
| 1 | BUG-003 | 1. Log in as `error_user` / `secret_sauce`. 2. Add Sauce Labs Backpack. 3. Open the cart and click Remove. |
| 2 | BUG-004 | 1. Open the login page. 2. Press Tab to focus an interactive element. 3. Inspect its focus styling. |
| 3 | BUG-005 | 1. Trigger a login error. 2. Tab to the notification close control. 3. Press Enter, then Space. |

### Regression checklist

Ten checks, estimated at about 15 minutes in total. They cover the core flow (login, add to cart, cart count, checkout) and every open bug.

| ID | Check | Covers |
|---|---|---|
| RC-001 | Valid login | Core flow |
| RC-002 | Invalid login error is readable | BUG-001 |
| RC-003 | Username clear control works | BUG-002 |
| RC-004 | Password clear control works | BUG-002 |
| RC-005 | Add product to cart | Core flow |
| RC-006 | Remove selected product | BUG-003 |
| RC-007 | Keyboard focus is visible | BUG-004 |
| RC-008 | Error notification can be dismissed by keyboard | BUG-005 |
| RC-009 | Cart count remains accurate | Core flow |
| RC-010 | Successful checkout | Core flow |

BUG-006 is not in the checklist because no fix is planned.

### Regression execution

**RUN-01 (baseline, 21–22 Dec 2026):** 4 passed, 6 failed. Each failing check corresponds to a reproduced bug.

| Result | Checks |
|---|---|
| Pass | RC-001, RC-005, RC-009, RC-010 (core flow) |
| Fail | RC-002 (BUG-001), RC-003 and RC-004 (BUG-002), RC-006 (BUG-003), RC-007 (BUG-004), RC-008 (BUG-005) |

No fix has been deployed to the public demo site. A post-fix re-run of the checklist is still to be recorded in the Regression Execution sheet; bug statuses stay **New** until a re-run shows the corresponding check passing.

### Won't Fix: BUG-006

The checkout overview page does not show product images. Product name, description, quantity and price are enough for a customer to identify and verify their order, and checkout is unaffected, so the issue was closed as Won't Fix. Revisit it only if user feedback or updated design requirements call for images at checkout.

### Risk assessment

The Login and Shopping Cart modules need the most further investigation. Login issues (clipped error text, non-functional clear icons, an error notification that cannot be dismissed by keyboard) affect usability and accessibility. The cart issue, where Remove does not remove the item, could lead to incorrect cart contents and orders.

### Notes on the findings

- BUG-003 was found using `error_user`, one of SauceDemo's intentionally faulty accounts. It confirms the defect exists for that account, but it is not evidence of a flaw in the standard flow.
- BUG-004 and BUG-005 are accessibility findings from keyboard-only navigation.
- BUG-002 expects the (×) icons to clear the fields. If the icons are only error indicators by design, the expected result in TC-020 should be corrected and the bug closed as not a defect.

## Automation suite

- Automated valid login and successful checkout scenarios (`test_login_and_successful_checkout`, covering TC-001 and TC-002 and matching regression checks RC-001 and RC-010).
- Used Python, Selenium WebDriver, and Firefox.
- Used Python unittest for test execution.

To run it:

```bash
pip install selenium
python test_saucedemo.py
```

Firefox must be installed. Recent Selenium versions download the matching driver automatically.

## Author
Rayean Mahmud Arnob
