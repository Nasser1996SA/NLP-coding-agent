# AI Powered Python Coding Agent
Prototype for Topic 4. No training or benchmark results are claimed yet.
## Mac setup
Install Docker Desktop for Apple Silicon and start it. Use Python 3.10 or 3.11.
```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
docker pull python:3.11-slim
```
## Golden Test Dataset
The dataset in `data/golden.json` contains 100 programming tasks and 400 test cases, with four tests per task.
Training uses 120 examples from the MBPP sanitized training split.
A preliminary textual similarity check at a threshold of 0.65 detected zero potential overlaps.
Semantic overlap and pretraining contamination cannot be ruled out.
Manual benchmark validation is still pending.
The dataset is frozen before fine-tuning for consistent evaluation.

## Training (Colab GPU)
Upload the project, install requirements, then run `python train.py` on a CUDA GPU. Download the adapter directory to the Mac. Training has not been executed here. Publish the adapter and model card to Hugging Face after validation.
## Evaluation (Mac with Docker running)
```sh
python evaluate.py --output results/base.json
python evaluate.py --adapter adapter --output results/tuned.json
python evaluate.py --adapter adapter --retries 2 --output results/agent.json
python analyze.py
streamlit run app.py
```
Run baseline before training if possible. For HumanEval, adapt the benchmark prompts and official check functions into the evaluator and report separately; not yet implemented. Docker isolation is a mitigation, not a guarantee. Tests are visible to the user and are not proof of general correctness. Internet documentation search is not implemented. Do not publish secrets. Record actual safety outcomes and representative errors, and prepare a recorded demo fallback.
