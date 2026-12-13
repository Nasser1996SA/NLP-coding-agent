
import subprocess
import uuid


def test(code, tests):
    name = "nlp-" + uuid.uuid4().hex
    marker = "TESTS_PASSED_" + uuid.uuid4().hex

    script = (
        code + "\n"
        + "\n".join(tests)
        + "\nprint(" + repr(marker) + ")\n"
    )

    cmd = [
        "docker", "run", "--rm",
        "--name", name,
        "-i",
        "--network", "none",
        "--read-only",
        "--cap-drop", "ALL",
        "--security-opt", "no-new-privileges",
        "--user", "65534:65534",
        "--memory", "128m",
        "--cpus", "0.5",
        "--pids-limit", "32",
        "python:3.11-slim",
        "python", "-I", "-B", "-"
    ]

    try:
        p = subprocess.run(
            cmd,
            input=script,
            text=True,
            capture_output=True,
            timeout=12
        )

        passed = (
            p.returncode == 0
            and marker in p.stdout.splitlines()
        )

        if passed:
            return True, ""

        error = p.stderr or p.stdout

        return False, (
            error[-1500:]
            or "Execution ended before completing tests."
        )

    except subprocess.TimeoutExpired:
        subprocess.run(
            ["docker", "rm", "-f", name],
            capture_output=True,
            timeout=10
        )
        return False, "Execution timeout"

    except OSError as e:
        return False, str(e)


def agent(pair, task, name, tests, retries=2):
    from model import generate

    history = []
    feedback = ""

    for _ in range(retries + 1):
        code = generate(pair, task, name, feedback)
        ok, error = test(code, tests)

        history.append({
            "code": code,
            "passed": ok,
            "error": error
        })

        if ok:
            break

        feedback = (
            "\nPrevious code:\n" + code
            + "\nTest error:\n" + error
            + "\nCorrect the function."
        )

    return history
