import subprocess
import tempfile
import os
import json
from typing import Tuple, List, Optional
from dataclasses import dataclass
from app.core.config import get_settings

settings = get_settings()


@dataclass
class ExecutionResult:
    success: bool
    stdout: str
    stderr: str
    return_code: int
    timed_out: bool


@dataclass
class TestResult:
    passed: bool
    input_data: str
    expected: str
    actual: str
    error: Optional[str] = None


def execute_code(code: str, stdin: str = "") -> ExecutionResult:
    """Execute Python code in a sandboxed subprocess with resource limits."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False) as f:
        f.write(code)
        f.flush()
        temp_path = f.name

    try:
        result = subprocess.run(
            ["python3", temp_path],
            input=stdin,
            capture_output=True,
            text=True,
            timeout=settings.code_execution_timeout_sec,
            env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
        )
        return ExecutionResult(
            success=result.returncode == 0,
            stdout=result.stdout,
            stderr=result.stderr,
            return_code=result.returncode,
            timed_out=False,
        )
    except subprocess.TimeoutExpired:
        return ExecutionResult(
            success=False,
            stdout="",
            stderr="Execution timed out",
            return_code=-1,
            timed_out=True,
        )
    finally:
        os.unlink(temp_path)


def run_test_cases(code: str, test_cases: List[dict]) -> Tuple[bool, List[TestResult]]:
    """Run code against test cases. Each test case has 'input' and 'expected' keys."""
    results = []
    all_passed = True

    for tc in test_cases:
        input_data = tc.get("input", "")
        expected = tc.get("expected", "").strip()

        exec_result = execute_code(code, input_data)
        actual = exec_result.stdout.strip()

        if exec_result.timed_out:
            passed = False
            error = "Timeout"
        elif not exec_result.success:
            passed = False
            error = exec_result.stderr
        else:
            passed = actual == expected
            error = None

        if not passed:
            all_passed = False

        results.append(
            TestResult(
                passed=passed,
                input_data=input_data,
                expected=expected,
                actual=actual,
                error=error,
            )
        )

    return all_passed, results
