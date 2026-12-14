import time
import json
import statistics
import platform
from pathlib import Path
from model import load
from runner import agent

start = time.perf_counter()
pair = load("adapter")
loading_time = time.perf_counter() - start

cases = [
    ("Return True if an integer is even.",
     "is_even",
     ["assert is_even(4) == True",
      "assert is_even(7) == False"]),

    ("Return the sum of two integers.",
     "add",
     ["assert add(2,3) == 5",
      "assert add(-2,2) == 0"]),

    ("Return characters at zero-based odd indices.",
     "odd_chars",
     ["assert odd_chars('banana') == 'aaa'",
      "assert odd_chars('') == ''"])
]

results = []

for task, name, tests in cases:
    start = time.perf_counter()
    history = agent(pair, task, name, tests, retries=2)
    elapsed = time.perf_counter() - start

    result = {
        "task": task,
        "seconds": round(elapsed, 2),
        "attempts": len(history),
        "passed": history[-1]["passed"]
    }

    results.append(result)
    print(result, flush=True)

report = {
    "machine": platform.machine(),
    "platform": platform.platform(),
    "model_loading_seconds": round(loading_time, 2),
    "adapter_size_bytes": Path(
        "adapter/adapter_model.safetensors"
    ).stat().st_size,
    "mean_request_seconds": round(
        statistics.mean(r["seconds"] for r in results), 2
    ),
    "results": results
}

Path("results/latency.json").write_text(
    json.dumps(report, indent=2)
)

print(json.dumps(report, indent=2))
