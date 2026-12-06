# Manual Test Cases – AgriChain QA Application

**Application:** Local AgriChain QA Demo  
**Input Page:** `/qa/input`  
**Result Page:** `/qa/result`

## 1. Input Page Test Cases

| TC ID | Test Scenario | Test Data | Expected Result |
|---|---|---|---|
| TC_01 | Verify input page loads | Open `/qa/input` | Input page loads successfully |
| TC_02 | Verify input field visibility | N/A | Input field is visible and enabled |
| TC_03 | Verify placeholder text | N/A | Placeholder displays `Enter String Input...` |
| TC_04 | Verify Submit button | N/A | Submit button is visible and clickable |
| TC_05 | Submit a valid string | `abcabcbb` | User is redirected to the result page |
| TC_06 | Submit an empty string | Empty input | Application handles empty input and displays result 0 |
| TC_07 | Submit repeated characters | `bbbbb` | Result is 1 |
| TC_08 | Submit a string with unique characters | `abcdef` | Result is 6 |
| TC_09 | Submit mixed-case characters | `aA` | Result is 2; comparison is case-sensitive |
| TC_10 | Submit special characters | `!@#!` | Result is 3 |
| TC_11 | Submit a string containing spaces | `a b a` | Spaces are treated as characters; result is 3 |
| TC_12 | Submit a numeric string | `12345123` | Result is 5 |

## 2. Result Page Test Cases

| TC ID | Test Scenario | Test Data | Expected Result |
|---|---|---|---|
| TC_13 | Verify result page loads | Submit `abcabcbb` | Result page loads successfully |
| TC_14 | Verify calculated output | `abcabcbb` | Output displays 3 |
| TC_15 | Verify original input | `abcabcbb` | Original submitted input is preserved |
| TC_16 | Verify Back to Home button | Click Back to Home | User is redirected to `/qa/input` |
| TC_17 | Verify result for all identical characters | `aaaa` | Result displays 1 |
| TC_18 | Verify result for an empty string | Empty input | Result displays 0 |

## 3. UI and Navigation Test Cases

| TC ID | Test Scenario | Expected Result |
|---|---|---|
| TC_19 | Verify application header | Header and branding are displayed |
| TC_20 | Verify Login and Register links | Links are visible |
| TC_21 | Verify navigation after submission | User reaches the result page |
| TC_22 | Verify navigation back to input page | User returns to the input page |
| TC_23 | Verify page layout | Input, buttons, and result content are properly aligned |
| TC_24 | Verify browser refresh on result page | Page behaves consistently without displaying an incorrect result |

## 4. Edge Cases and Additional Checks

- Test a very long input string.
- Test strings containing only special characters.
- Test strings containing numbers, spaces, and mixed-case letters.
- Verify that duplicate characters outside the current non-repeating substring do not affect the calculation.
- Verify that the application does not crash for unusual input.

## Test Execution Summary

| Metric | Count |
|---|---:|
| Total manual test cases | 24 |
| Executed | Pending |
| Passed | Pending |
| Failed | Pending |

**Note:** These are planned manual test cases. Execution status should be updated after manually verifying the corresponding scenarios.