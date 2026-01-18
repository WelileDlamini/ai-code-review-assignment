# AI Code Review Assignment (Python)

# AI Code Review Assignment (Python)

## Candidate
- Name: Welile Ndabenhle Dlamini
- Approximate time spent: 66 minutes

---

# Task 1 — Average Order Value

## 1) Code Review Findings
### Critical bugs
- The function divides by the total number of orders instead of the number of non-cancelled orders, producing an incorrect average.
- A 'ZeroDivisionError' occurs if all orders are cancelled or the input list is empty.

### Edge cases & risks
- Empty input list.
- All orders having status "cancelled".
- Missing keys ("status" or "amount") in order dictionaries.
- Non-numeric order amounts.

### Code quality / design issues
- Implicit assumption that all orders are valid and well-formed.
- Lack of defensive programming and input validation.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Count only non-cancelled orders when computing the average.
- Safely handle empty or fully cancelled datasets.
- Use defensive dictionary access and explicit numeric conversion.

### Corrected code
See 'correct_task1.py'

> Note: The original AI-generated code is preserved in 'task1.py'.

### Testing Considerations
- Empty list input (should return '0.0').
- All orders cancelled.
- Mixed cancelled and non-cancelled orders.
- Orders with missing or malformed fields.
- Floating-point and integer order amounts.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates average order value by summing the amounts of all non-cancelled orders and dividing by the number of orders. It correctly excludes cancelled orders from the calculation.

### Issues in original explanation
- Claims cancelled orders are excluded from the calculation, but the divisor still includes them.
- Does not mention behavior for empty inputs or fully cancelled datasets.

### Rewritten explanation
- This function computes the average order value by summing the amounts of non-cancelled orders and dividing by the number of valid (non-cancelled) orders only. Cancelled orders are fully excluded. If no valid orders exist, the function safely returns '0.0'.

## 4) Final Judgment
- Decision: **Request Changes**
- Justification: The original implementation contains a logic error that leads to incorrect averages and runtime failures.
- Confidence & unknowns: High confidence in the fix; assumptions about order schema are documented but not enforced.

---

# Task 2 — Count Valid Emails

## 1) Code Review Findings
### Critical bugs
- Any string containing "@" is treated as a valid email, which is incorrect.
- Strings with multiple "@" characters or empty local/domain parts are misclassified as valid.

### Edge cases & risks
- Non-string values in the input list.
- Emails like "@", "a@", "@b", or "a@@b".
- Leading/trailing whitespace.

### Code quality / design issues
- Oversimplified validation logic.
- Misleading function behavior relative to its name.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Ensure the input is a string.
- Require exactly one "@" character.
- Require non-empty local and domain components.

### Corrected code
See 'correct_task2.py'

> Note: The original AI-generated code is preserved in 'task2.py'.

### Testing Considerations
- Valid emails ("user@example.com").
- Invalid formats (multiple '@', missing parts).
- Non-string inputs.
- Empty input list.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function counts the number of valid email addresses in the input list. It safely ignores invalid entries and handles empty input correctly.

### Issues in original explanation
- Overstates correctness of validation.
- Implies compliance with email standards that are not implemented.

### Rewritten explanation
- This function counts email addresses that meet a basic structural validity check. A valid email must be a string containing exactly one "@" character with non-empty local and domain parts. Invalid entries are ignored safely.

## 4) Final Judgment
- Decision: **Reject**
- Justification: The original implementation does not correctly validate email addresses and the explanation is misleading.
- Confidence & unknowns: High confidence; full RFC compliance is intentionally out of scope.

---

# Task 3 — Aggregate Valid Measurements

## 1) Code Review Findings
### Critical bugs
- The function divides by the total number of input values instead of the number of valid measurements.
- A 'ZeroDivisionError' occurs when all values are 'None' or invalid.
- Non-numeric values cause runtime exceptions.

### Edge cases & risks
- Lists containing only 'None'.
- Mixed numeric and non-numeric values.
- String values that cannot be converted to floats.

### Code quality / design issues
- Unsafe type assumptions.
- Misalignment between implementation and explanation.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Count only successfully converted numeric values.
- Use 'try/except' to safely handle invalid inputs.
- Return '0.0' when no valid measurements exist.

### Corrected code
See 'correct_task3.py'

> Note: The original AI-generated code is preserved in 'task3.py'.

### Testing Considerations
- All values valid.
- All values 'None.
- Mixed numeric, string, and invalid entries.
- Empty list input.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates the average of valid measurements by ignoring missing values (None) and averaging the remaining values. It safely handles mixed input types and ensures an accurate average

### Issues in original explanation
- Claims safe handling of mixed types, which is not true.
- Does not mention division by total length instead of valid values.

### Rewritten explanation
- This function calculates the average of valid numeric measurements by ignoring 'None' values and non-numeric inputs. Only successfully converted numeric values are included. If no valid values are present, the function returns '0.0'.

## 4) Final Judgment
- Decision: **Reject**
- Justification: The original code is unsafe, incorrect, and inconsistent with its explanation.
- Confidence & unknowns: High confidence; numeric conversion rules are explicit and documented.
