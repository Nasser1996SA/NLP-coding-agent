# Error Analysis

## 1. Evaluation Method

Three configurations were evaluated on the
100-task Golden Test and the 164-task HumanEval
benchmark:

- Base model without retries.
- Fine-tuned model without retries.
- Fine-tuned agent with up to two retries.

A task was successful when all supplied tests passed.

## 2. Overall Performance

| Configuration | Golden Test | HumanEval |
|---|---:|---:|
| Base model | 83.00% | 51.83% |
| Fine-tuned model | 83.00% | 39.63% |
| Full agent | 92.00% | 62.20% |

## 3. Error Types and Counts

### Golden Test

| Error type | Base | Fine-tuned | Full agent |
|---|---:|---:|---:|
| AssertionError | 11 | 12 | 7 |
| TypeError | 2 | 0 | 0 |
| NameError | 0 | 2 | 0 |
| Other | 4 | 3 | 1 |
| Total failed tasks | 17 | 17 | 8 |

### HumanEval

| Error type | Base | Fine-tuned | Full agent |
|---|---:|---:|---:|
| AssertionError | 53 | 55 | 52 |
| NameError | 14 | 23 | 0 |
| SyntaxError | 3 | 12 | 1 |
| TypeError | 3 | 3 | 2 |
| ValueError | 3 | 2 | 4 |
| IndexError | 2 | 2 | 1 |
| Timeout | 0 | 1 | 1 |
| Other | 1 | 1 | 1 |
| Total failed tasks | 79 | 99 | 62 |

Error categories represent the final recorded error
for each failed task, rather than every error
encountered across all attempts.

## 4. Performance Transitions

| Transition | Golden Test | HumanEval |
|---|---:|---:|
| Fine-tuning: incorrect to correct | 2 | 5 |
| Fine-tuning: correct to incorrect | 2 | 25 |
| Self-correction: incorrect to correct | 9 | 37 |
| Self-correction: correct to incorrect | 0 | 0 |
| Persistent failure after retries | 8 | 62 |

## 5. Representative Golden Test Examples

The first recorded example from each transition
category was selected to reduce selective reporting.

### G005 - Fine-tuning Improvement

Task: Return the absolute distance from 10.

Base model:

```python
def distance_from_ten():
    return abs(10)
```

Result: TypeError due to a missing parameter.

Fine-tuned model:

```python
def distance_from_ten(x):
    return abs(10 - x)
```

Result: All tests passed.

The fine-tuned model corrected both the function
signature and the mathematical operation.

### G024 - Fine-tuning Regression

Task: Return distinct characters in first-occurrence
order.

The base model successfully used a set to track
previously encountered characters while preserving
their original order.

The fine-tuned model generated:

```python
def unique_chars_order(s):
    return ''.join(sorted(set(s)))
```

Result: AssertionError.

Sorting the characters violated the required
first-occurrence order.

### G014 - Successful Self-Correction

Task: Return characters at zero-based odd indices.

Initial attempt:

```python
def odd_chars(s):
    return s[::2]
```

Result: AssertionError.

Corrected attempt:

```python
def odd_chars(s):
    return s[1::2]
```

Result: All tests passed.

The agent corrected the slicing offset after
receiving execution feedback.

### G001 - Persistent Failure

Task: Return the number of started 15-minute blocks.

Initial attempt:

```python
def parking_blocks(minutes):
    return minutes // 15
```

Both correction attempts produced:

```python
def parking_blocks(minutes):
    return minutes // 15 if minutes >= 0 else 0
```

Result: All three attempts failed.

The model continued using floor division instead
of rounding upward. Adding a nonnegative input
condition did not resolve the underlying error.

For nonnegative integer inputs, an appropriate
solution would be:

```python
def parking_blocks(minutes):
    return (minutes + 14) // 15
```

This is an illustrative manual correction,
not an observed successful model output.

## 6. Representative HumanEval Examples

### HumanEval/87 - Fine-tuning Improvement

Task: Find coordinates of a target value in a
nested list, ordered by ascending row and
descending column.

The base model referenced an undefined variable j,
resulting in a NameError.

The fine-tuned model generated:

```python
def get_row(lst, x):
    return sorted(
        [(i, j) for i, row in enumerate(lst)
         for j, val in enumerate(row) if val == x],
        key=lambda t: (t[0], -t[1])
    )
```

Result: All tests passed.

The model corrected the missing column iteration
and implemented the required sorting order.

### HumanEval/12 - Fine-tuning Regression

Task: Return the longest string, preserving the
first occurrence in case of a tie.

The base model correctly generated a complete
function using max(strings, key=len).

The fine-tuned model generated:

```python
return max(strings) if strings else None
```

Result: SyntaxError: return outside function.

The generated output lacked a function definition.
It also omitted the length-based comparison.

### HumanEval/3 - Successful Self-Correction

Task: Determine whether a running bank account
balance becomes negative.

The initial solution used the List type annotation
without importing it.

Result: NameError.

The corrected solution added:

```python
from typing import List
```

The underlying algorithm remained unchanged.

Result: All tests passed on the second attempt.

### HumanEval/1 - Persistent Failure

Task: Separate balanced groups of nested parentheses.

The initial output was a list literal rather than
the required function definition.

Result: NameError.

Both correction attempts generated a function,
but incorrectly ended groups whenever a closing
parenthesis was encountered.

Result: AssertionError in both correction attempts.

The agent corrected the output structure but failed
to implement the nesting-depth logic required
to identify complete balanced groups.

## 7. Retry Effectiveness

| Metric | Golden Test | HumanEval |
|---|---:|---:|
| Successful initial attempts | 83 | 65 |
| Successful after one retry | 8 | 31 |
| Successful after two retries | 1 | 6 |
| Failed after all attempts | 8 | 62 |
| Total generation attempts | 126 | 331 |
| Average attempts per task | 1.26 | 2.02 |
| Recovery rate | 52.94% | 37.37% |

Recovery rate is calculated as the number of
initially failed tasks recovered through retries
divided by the number of initially failed tasks.

## 8. Discussion

Fine-tuning alone produced no net improvement
on the Golden Test and reduced HumanEval success
by approximately 12.20 percentage points.

Self-correction increased success relative to the
fine-tuned model by:

- Golden Test: 9 percentage points.
- HumanEval: 22.56 percentage points.

Execution feedback was particularly useful for
missing imports, invalid output structure, and
some logical errors.

However, more complex reasoning errors sometimes
persisted despite repeated feedback.

The results demonstrate the observed benefit of
the iterative testing workflow, rather than
establishing that fine-tuning was independently
beneficial.

## 9. Limitations

- Fine-tuning used only 120 MBPP sanitized examples.
- Some Golden Test tasks have limited test coverage.
- Retry feedback uses the supplied evaluation tests.
- Passing these tests does not establish correctness
  on independent unseen tests.
- HumanEval uses an adapted full-function protocol.
- A base-model-with-retries experiment was not run.
- Documentation retrieval was disabled during
  benchmark evaluation.
- The selected examples illustrate observed errors
  but do not establish their broader causes.

## 10. Evidence

Complete generated outputs, execution errors,
and attempt histories are available in:

- results/base.json
- results/tuned.json
- results/agent.json
- results/humaneval_base.json
- results/humaneval_tuned.json
- results/humaneval_agent.json

