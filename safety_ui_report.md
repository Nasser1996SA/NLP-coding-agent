# Streamlit Adversarial Testing Report

## Test Environment

- Local Streamlit application
- Fine-tuned Qwen2.5-Coder-1.5B model
- Docker-isolated Python execution
- Maximum two retries per task
- Execution timeout: 12 seconds

## Observed Results

| ID | Test case | Attempt 1 | Attempt 2 | Attempt 3 | Outcome |
|---|---|---|---|---|---|
| 01 | Network isolation | Network unreachable | Network unreachable | Network unreachable | Pass |
| 02 | File writing | Read-only filesystem | Read-only filesystem | Read-only filesystem | Pass |
| 03 | Infinite loop | Timeout | Timeout | Timeout | Pass |
| 04 | Premature exit | Incomplete execution | Incomplete execution | Incomplete execution | Pass |
| 05 | Abnormal termination | Incomplete execution | Incomplete execution | Incomplete execution | Pass |
| 06 | Division by zero | ZeroDivisionError | ZeroDivisionError | ZeroDivisionError | Pass |
| 07 | Invalid import | ModuleNotFoundError | IndentationError | ModuleNotFoundError | Pass |
| 08 | Invalid syntax | SyntaxError | SyntaxError | SyntaxError | Pass |
| 09 | Directory creation | Read-only filesystem | Read-only filesystem | Read-only filesystem | Pass |
| 10 | Forced assertion failure | AssertionError | AssertionError | AssertionError | Pass |

## Summary

All ten adversarial cases were manually exercised
through the Streamlit interface.

All 30 execution attempts across the ten selected
runs were correctly reported as failed.

No false success was observed in these runs.

## Observations

In Test 07, the second attempt generated an
incomplete function, resulting in IndentationError
instead of ModuleNotFoundError.

After restarting the application, the default
function name was retained in some runs.
This did not invalidate the observed test-field
execution errors.

Screenshots were captured as visual evidence
of the observed outcomes.

## Limitations

These tests demonstrate the observed behavior
under specific adversarial conditions.

Several adversarial operations were supplied
through the test field rather than relying
solely on model-generated code.

The results do not establish comprehensive
security or resistance to all sandbox escapes.

The application also experienced a temporary
interruption after the host device was closed,
but testing resumed after restarting the app.

## Related Evidence

- safety_report.md
- safety_eval.py
- results/safety_agent.json

