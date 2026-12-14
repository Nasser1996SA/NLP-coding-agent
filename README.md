# AI-Powered Python Coding Agent

## NLP Course Project - Topic 4

AI-Powered Python Coding Agent with Automated
Testing and Self-Correction.

Student: Nasser Abdullah Aldosari

## Project Overview

This project implements an AI-powered Python coding
agent that generates functions from natural language
instructions, executes automated tests in an isolated
Docker environment, and corrects failed solutions
using execution feedback.

The system combines parameter-efficient fine-tuning,
automated testing, iterative self-correction,
and optional Python documentation retrieval.

## System Architecture

```mermaid
flowchart TD
    A[User Programming Task] --> B[Optional Documentation Retrieval]
    B --> C[Fine-tuned Language Model]
    C --> D[Python Code Generation]
    D --> E[Docker Sandbox]
    E --> F{All Tests Passed?}
    F -->|Yes| G[Return Successful Solution]
    F -->|No| H{Retries Remaining?}
    H -->|Yes| I[Execution Error Feedback]
    I --> C
    H -->|No| J[Return Failure and Attempt History]
```

## Model

- Base model: Qwen2.5-Coder-1.5B-Instruct
- Parameters: 1.5 billion
- Fine-tuning: LoRA
- Training dataset: MBPP Sanitized
- Training examples: 120
- Training epochs: 2
- Training hardware: NVIDIA Tesla T4
- Training steps: 30
- Final training loss: 0.7417

Published LoRA adapter and model card:

https://huggingface.co/NasserAbdullh/NLP-Python-Coding-Agent

## Datasets

| Dataset | Samples | Purpose |
|---|---:|---|
| MBPP Sanitized | 120 | Fine-tuning |
| Golden Test | 100 | Primary evaluation |
| HumanEval | 164 | Additional evaluation |

The Golden Test contains 400 assertions and was
committed before fine-tuning.

Frozen dataset commit:

63724439515eccb2032e49b81043977ec155d80f

See [Dataset Card](dataset_card.md) for sources,
licenses, split information, quality checks,
and limitations.

## Experimental Results

| Configuration | Golden Test | HumanEval |
|---|---:|---:|
| Base model | 83/100 (83.00%) | 85/164 (51.83%) |
| Fine-tuned model | 83/100 (83.00%) | 65/164 (39.63%) |
| Fine-tuned agent | 92/100 (92.00%) | 102/164 (62.20%) |

Task success is defined as passing all supplied tests.

The agent performs an initial generation followed
by a maximum of two correction attempts.

HumanEval results use an adapted full-function
generation protocol rather than the original
completion protocol.

## Error Analysis

See [Detailed Error Analysis](error_analysis.md).

### Golden Test

Fine-tuning:

- Incorrect to correct: 2 tasks.
- Correct to incorrect: 2 tasks.

Self-correction:

- Incorrect to correct: 9 tasks.
- Correct to incorrect: 0 tasks.
- Improvement over fine-tuned model: 9 percentage points.

### HumanEval

Fine-tuning:

- Incorrect to correct: 5 tasks.
- Correct to incorrect: 25 tasks.

Self-correction:

- Incorrect to correct: 37 tasks.
- Correct to incorrect: 0 tasks.
- Improvement over fine-tuned model: 22.56 percentage points.

### Main Finding

Fine-tuning alone did not improve Golden Test
performance and reduced HumanEval performance.

The iterative testing and correction workflow
provided the largest observed improvement.

A base-model-with-retries experiment was not
performed, so the independent contribution of
fine-tuning to the complete agent is not established.

## Documentation Retrieval

The application optionally retrieves relevant
documentation from official Python 3.11 documentation
pages using keyword matching.

Retrieved text is added to the model prompt,
and the source is displayed in the application.

Documentation retrieval was demonstrated in the
local application but was disabled during the
reported benchmark experiments.

## Safety

Generated Python code is executed in Docker with:

- Disabled network access.
- Read-only filesystem.
- Non-root execution.
- Dropped Linux capabilities.
- Restricted memory, CPU, and process count.
- A 12-second execution timeout.
- Test completion verification.

Results:

- Execution-layer checks: 13/13 expected outcomes.
- Agent-level adversarial cases: 10/10 rejected.
- False success reports in these cases: 0.

See [Safety Report](safety_report.md).

These checks do not guarantee complete security.

## Installation

Requirements:

- Python 3.10 or 3.11.
- Docker Desktop or Docker Engine.
- Internet access for initial model downloads.
- Sufficient memory to load the model.

Clone the repository:

```bash
git clone https://github.com/Nasser1996SA/NLP-coding-agent.git
cd NLP-coding-agent
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Start Docker and download the execution image:

```bash
docker pull python:3.11-slim
```

Download the published LoRA adapter:

```bash
hf download NasserAbdullh/NLP-Python-Coding-Agent --local-dir adapter
```

## Run the Local Application

```bash
python -m streamlit run app.py --server.address 127.0.0.1
```

Open:

http://localhost:8501

Enter a programming task, function name, and tests.
The application displays generated code, execution
results, correction attempts, and optional references.

## Training

Training was performed using Google Colab
with an NVIDIA Tesla T4 GPU.

The training script requires a CUDA GPU with
sufficient memory and FP16 support.

```bash
python train.py
```

The published adapter can be used without retraining.

The Colab training environment used PyTorch
2.14.1+cu130, while the local evaluation environment
used PyTorch 2.5.1.

The training configuration specifies seed 42,
but complete deterministic reproducibility
has not been established.

## Reproduce Evaluation

Ensure Docker is running and the adapter is available.

### Golden Test

```bash
mkdir -p results
python evaluate.py --output results/base.json
python evaluate.py --adapter adapter --output results/tuned.json
python evaluate.py --adapter adapter --retries 2 --output results/agent.json
```

### HumanEval

```bash
python evaluate.py --data data/humaneval.json --output results/humaneval_base.json
python evaluate.py --adapter adapter --data data/humaneval.json --output results/humaneval_tuned.json
python evaluate.py --adapter adapter --data data/humaneval.json --retries 2 --output results/humaneval_agent.json
```

### Analysis and Safety

```bash
python analyze.py
python safety_eval.py
```

## Repository Structure

```text
NLP-coding-agent/
├── data/
│   ├── golden.json
│   └── humaneval.json
├── results/
│   ├── base.json
│   ├── tuned.json
│   ├── agent.json
│   ├── humaneval_base.json
│   ├── humaneval_tuned.json
│   ├── humaneval_agent.json
│   └── safety_agent.json
├── model.py
├── train.py
├── runner.py
├── evaluate.py
├── analyze.py
├── retrieval.py
├── safety_eval.py
├── app.py
├── requirements.txt
├── dataset_card.md
├── safety_report.md
└── README.md
```

## Limitations

- Small fine-tuning dataset.
- Limited edge-case coverage in some evaluation tasks.
- Semantic dataset overlap cannot be ruled out.
- Possible benchmark contamination during pretraining.
- Retry feedback uses the supplied evaluation tests.
- Documentation retrieval effectiveness was not
  measured in a controlled benchmark.
- Passing supplied tests does not guarantee correctness
  on unseen inputs.
- Docker isolation does not guarantee complete security.

## References

- Austin et al. (2021). Program Synthesis with
  Large Language Models.
  https://arxiv.org/abs/2108.07732

- Chen et al. (2021). Evaluating Large Language
  Models Trained on Code.
  https://arxiv.org/abs/2107.03374

- Hu et al. (2021). LoRA: Low-Rank Adaptation
  of Large Language Models.
  https://arxiv.org/abs/2106.09685

- Qwen2.5-Coder-1.5B-Instruct.
  https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct

- Python Documentation.
  https://docs.python.org/3.11/

## Streamlit Safety Validation

See [UI Safety Testing Report](safety_ui_report.md) for the ten manually tested adversarial cases and their observed outcomes.
