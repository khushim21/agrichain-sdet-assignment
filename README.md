# AgriChain – SDET Assignment

## 1. Project Overview

This project contains a Python solution for finding the length of the longest substring without repeating characters, along with a Selenium-based automation framework to test a web application workflow.

The project includes:

- Python implementation of the longest substring problem.
- Flask-based local demo application.
- Selenium WebDriver automation using Python.
- Pytest-based test execution and reporting.
- Page Object Model (POM) design pattern.
- Manual test scenarios covering functional, boundary, and UI testing.
- Self-contained HTML test reports.

**Important:** The AgriChain website described in the assignment was hypothetical. A local Flask application was created to replicate the specified input and result page workflow for automation testing. It is not the actual AgriChain production website.

---

## 2. Problem Statement

Given a string, find the length of the longest substring that contains no repeating characters.

### Examples

| Input | Expected Output |
|---|---:|
| `abcabcbb` | 3 |
| `bbbbb` | 1 |
| `pwwkew` | 3 |
| `abcdef` | 6 |
| `abba` | 2 |
| Empty string | 0 |

### Approach

The solution uses the **Sliding Window technique** with a dictionary to store the most recent index of each character.

1. Maintain a left pointer representing the beginning of the current window.
2. Iterate through the string using a right pointer.
3. If a character repeats within the current window, move the left pointer to the position after its previous occurrence.
4. Update the character's latest index in the dictionary.
5. Calculate the current window length and update the maximum length.

**Time Complexity:** O(n)

**Space Complexity:** O(min(n, k)), where n is the input length and k is the character set size.

**Implementation:** `problem1.py`

---

## 3. Automation Framework

The project uses the following technologies and design approaches:

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Selenium WebDriver | Browser automation |
| Pytest | Test execution and parameterization |
| Page Object Model (POM) | Separation of page locators and actions from test logic |
| Pytest HTML | Generation of execution reports |
| Flask | Local demo web application |

### Framework Design

The automation framework follows the Page Object Model (POM).

- `BasePage`: Contains reusable Selenium actions such as locating elements, clicking, entering text, and retrieving text or attributes.
- `HomePage`: Contains input page locators and actions.
- `ResultPage`: Contains result page locators and actions.
- `conftest.py`: Provides the WebDriver fixture and browser setup and teardown.
- `test_web_flow.py`: Contains parameterized Selenium test cases for the application workflow.
- `test_algorithm.py`: Contains unit tests for the Python solution.

### Project Structure

```text
agrichain-sdet-assignment/
|
+-- app.py
+-- problem1.py
+-- requirements.txt
+-- README.md
+-- manual_test_cases.md
+-- .gitignore
|
+-- config/
|   +-- config.py
|
+-- pages/
|   +-- base_page.py
|   +-- home_page.py
|   +-- result_page.py
|
+-- tests/
|   +-- conftest.py
|   +-- test_algorithm.py
|   +-- test_web_flow.py
|
+-- templates/
|   +-- input.html
|   +-- result.html
|
+-- static/
|   +-- style.css
|
+-- reports/
|   +-- selenium_report.html
|   +-- complete_test_report.html
|
+-- screenshots/
+-- utilities/
```

---

## 4. Application Workflow

The local demo application replicates the input and result page workflow described in the assignment.

### Workflow

1. Open the input page.
2. Enter a string in the input field.
3. Click the Submit button.
4. The application calculates the length of the longest substring without repeating characters.
5. The result page displays the calculated output.
6. Click Back to Home to return to the input page.

### Application URLs

- Input page: `http://127.0.0.1:5002/qa/input`
- Result page: `http://127.0.0.1:5002/qa/result`

---

## 5. Test Coverage

### 5.1 Algorithm Tests

The algorithm tests cover:

- Normal strings.
- Repeated characters.
- Empty strings.
- Strings containing unique characters.
- Case sensitivity.
- Numeric strings.
- Whitespace.
- Special characters.
- Repeating characters at different positions.

**Test file:** `tests/test_algorithm.py`

**Total test cases:** 12

### 5.2 Web Automation Tests

The Selenium tests cover:

- Opening the input page.
- Entering different strings.
- Submitting input.
- Verifying the original submitted input.
- Validating calculated results.
- Handling empty input.
- Testing case-sensitive input.
- Navigating back to the home page.

**Test file:** `tests/test_web_flow.py`

**Total test cases:** 10

### 5.3 Manual Testing

Manual test scenarios are documented in:

`manual_test_cases.md`

These cover:

- Input page validation.
- Result page verification.
- Functional scenarios.
- UI checks.
- Navigation.
- Boundary and edge cases.

Note: Manual test cases are documented for execution. They should not be considered executed unless individually verified.

---

## 6. Installation and Setup

### Prerequisites

- Python 3.x
- Google Chrome
- Compatible ChromeDriver
- Visual Studio Code (recommended)

### Step 1: Open the project

Extract the project folder and open the inner `agrichain-sdet-assignment` directory in Visual Studio Code.

### Step 2: Create a virtual environment

Open the terminal in the project directory and run:

```powershell
python -m venv venv
```

### Step 3: Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### Step 5: Configure ChromeDriver

The framework supports automatic ChromeDriver management through Selenium Manager.

If Selenium Manager is unavailable or blocked by system security policies, download a ChromeDriver version compatible with your installed Chrome browser.

Set the ChromeDriver path using an environment variable in PowerShell:

```powershell
$env:CHROMEDRIVER_PATH="C:\path\to\chromedriver.exe"
```

If Chrome is installed in a non-standard location, optionally configure its executable path:

```powershell
$env:CHROME_BINARY="C:\path\to\chrome.exe"
```

These environment variables are optional and do not need to be added to the source code.

### Step 6: Start the Flask application

Open a terminal in the project directory and run:

```powershell
python app.py
```

Keep the Flask application running while executing Selenium tests.

The application will be available at:

`http://127.0.0.1:5002/qa/input`

---

## 7. Running the Tests

Ensure the virtual environment is activated before executing the commands.

### Run all tests

```powershell
python -m pytest -v
```

### Run algorithm tests only

```powershell
python -m pytest -v tests/test_algorithm.py
```

### Run Selenium tests only

```powershell
python -m pytest -v tests/test_web_flow.py
```

**Important:** The Flask application must be running before executing the Selenium web tests.

---

## 8. Generating HTML Reports

The project uses the `pytest-html` plugin to generate self-contained HTML reports.

### Generate the Selenium report

```powershell
python -m pytest -v tests/test_web_flow.py --html=reports/selenium_report.html --self-contained-html
```

### Generate the complete test report

```powershell
python -m pytest -v --html=reports/complete_test_report.html --self-contained-html
```

### Open the complete report

```powershell
Start-Process .\reports\complete_test_report.html
```

The generated reports are stored in the `reports/` directory.

---

## 9. Test Execution Results

The latest complete automated test execution produced the following results:

| Test Category | Passed | Failed |
|---|---:|---:|
| Python Algorithm Tests | 12 | 0 |
| Selenium Web Automation Tests | 10 | 0 |
| **Total** | **22** | **0** |

**Overall Result: 22/22 automated tests passed.**

Execution time: Approximately 36.70 seconds.

The complete execution report is available at:

`reports/complete_test_report.html`

The Selenium-specific report is available at:

`reports/selenium_report.html`

---

## 10. Future Enhancements

Potential improvements to the framework include:

- Screenshot capture automatically on test failure.
- Cross-browser test execution.
- Environment-based configuration for multiple environments.
- Integration with a CI/CD pipeline.
- Expanded validation for very large input strings.
- Additional negative and boundary test scenarios.

---

## End of Assignment