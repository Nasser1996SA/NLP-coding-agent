# Dataset Card

## Project

AI-Powered Python Coding Agent with Automated
Testing and Self-Correction.

## Dataset Summary

| Dataset | Split | Samples | Purpose |
|---|---|---:|---|
| MBPP Sanitized | Train | 120 | LoRA fine-tuning |
| Golden Test | Held-out | 100 | Primary evaluation |
| HumanEval | Test | 164 | Additional evaluation |

## 1. MBPP

Source: Google Research, Austin et al. (2021).

https://huggingface.co/datasets/google-research-datasets/mbpp

License: CC BY 4.0.

https://creativecommons.org/licenses/by/4.0/

The sanitized configuration contains:

- Training: 120 samples
- Testing: 257 samples
- Validation: 43 samples
- Prompting: 7 samples

Only the 120 training samples were used.

Training examples were checked using Python AST
parsing and formatted as instruction-response
pairs for supervised LoRA fine-tuning.

The remaining MBPP splits were not used.

## 2. Golden Test

File: data/golden.json

A project-specific evaluation dataset prepared
with AI assistance before fine-tuning.

- 100 programming tasks.
- 100 unique task IDs.
- 400 executable assertions.
- Four tests per task.
- No duplicate task descriptions detected.
- No invalid assertion syntax detected.

Tasks cover numerical operations, strings,
lists, dictionaries, and basic algorithms.

The dataset was committed before training:

63724439515eccb2032e49b81043977ec155d80f

It was kept unchanged during the experiments.

The Golden Test was not used for fine-tuning.

The same tasks and assertions were used for
all three experimental configurations.

## 3. HumanEval

Source: OpenAI, Chen et al. (2021).

https://huggingface.co/datasets/openai/openai_humaneval

Original repository:

https://github.com/openai/human-eval

License: MIT.

All 164 test tasks were used for additional
evaluation.

The dataset was converted into the project's
JSON format containing task descriptions,
function names, task IDs, and executable tests.

Canonical solutions were excluded from the
evaluation input.

The evaluation uses full-function generation
rather than the original completion protocol.

## 4. Data Overlap Checks

Golden Test descriptions were compared against
all 120 MBPP training prompts using Python
SequenceMatcher.

Similarity threshold: 0.65.

Potential textual overlaps detected: 0.

This check does not establish the absence of
semantic overlap or pretraining contamination.

A separate HumanEval overlap audit was not
performed.

## 5. Quality Checks

The Golden Test was checked for:

- Unique identifiers.
- Duplicate task descriptions.
- Number of assertions.
- Valid Python assertion syntax.

A qualitative review identified limitations
in edge-case coverage for some tasks.

Independent execution of reference solutions
for every Golden Test task was not completed.

## 6. Limitations

- Small fine-tuning dataset.
- Limited coverage of complex programming tasks.
- Some Golden Test tasks have weak edge-case coverage.
- Public benchmarks may occur in model pretraining.
- Retry feedback uses the evaluation assertions.
- Results do not guarantee correctness on unseen tests.

## 7. References

Austin et al. (2021).
Program Synthesis with Large Language Models.
https://arxiv.org/abs/2108.07732

Chen et al. (2021).
Evaluating Large Language Models Trained on Code.
https://arxiv.org/abs/2107.03374
