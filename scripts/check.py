from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"


class Check:
    def __init__(self) -> None:
        self.failed = False

    def run(self, name: str, condition: bool, detail: str = "") -> bool:
        status = "PASS" if condition else "FAIL"
        print(f"{status:<4} {name}" + (f" - {detail}" if detail else ""))
        if not condition:
            self.failed = True
        return condition


def process(command: list[str], env: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, cwd=ROOT, env=env, capture_output=True, text=True, check=False)


def git_output(args: list[str]) -> str:
    result = process(["git", *args])
    return result.stdout if result.returncode == 0 else ""


def check_structure(check: Check) -> None:
    required = [
        ROOT / "src/hello/__init__.py",
        ROOT / "src/hello/main.py",
        ROOT / "src/hello/__main__.py",
        ROOT / "src/hello/calc.py",
        ROOT / "tests/test_basic.py",
        ROOT / "requirements.txt",
        ROOT / "requirements-dev.txt",
        ROOT / "pytest.ini",
        ROOT / "scripts/run.sh",
        ROOT / "scripts/run.bat",
        ROOT / "scripts/ci.sh",
        ROOT / "scripts/ci.bat",
        ROOT / "scripts/check.py",
    ]
    missing = [str(path.relative_to(ROOT)) for path in required if not path.is_file()]
    check.run("structure", not missing, ", ".join(missing) if missing else "required files present")

    prompt_names = ["git-init", "create-project", "create-build", "create-actions", "check", "init"]
    missing_prompts = [name for name in prompt_names if not (ROOT / f".github/prompts/{name}.prompt.md").is_file()]
    check.run("prompts", not missing_prompts, ", ".join(missing_prompts) if missing_prompts else "six prompt files present")

    init_prompt = (ROOT / ".github/prompts/init.prompt.md")
    if init_prompt.is_file():
        text = init_prompt.read_text(encoding="utf-8")
        order = [text.find(f"`{name}`") for name in ["git-init", "create-project", "create-build", "create-actions", "check"]]
        check.run("init-order", all(value >= 0 for value in order) and order == sorted(order), "ordered init steps")
    else:
        check.run("init-order", False, "init.prompt.md missing")


def check_configuration(check: Check) -> None:
    required_ignore = ["build/", "dist/", ".venv/", "__pycache__/", ".pytest_cache/", "*.spec", ".env"]
    ignore_text = (ROOT / ".gitignore").read_text(encoding="utf-8") if (ROOT / ".gitignore").is_file() else ""
    missing_ignore = [rule for rule in required_ignore if rule not in ignore_text.splitlines()]
    check.run("gitignore", not missing_ignore, ", ".join(missing_ignore) if missing_ignore else "ignore rules present")

    pytest_text = (ROOT / "pytest.ini").read_text(encoding="utf-8") if (ROOT / "pytest.ini").is_file() else ""
    check.run("pytest-config", "pythonpath = src" in pytest_text and "testpaths = tests" in pytest_text, "pythonpath/testpaths")

    dev_text = (ROOT / "requirements-dev.txt").read_text(encoding="utf-8") if (ROOT / "requirements-dev.txt").is_file() else ""
    dev_ok = all(name in dev_text.lower() for name in ["requirements.txt", "pytest", "pyinstaller", "pyyaml"])
    check.run("dev-dependencies", dev_ok, "requirements-dev.txt")


def check_workflow(check: Check) -> None:
    workflow = ROOT / ".github/workflows/ci.yml"
    if not workflow.is_file():
        check.run("workflow", False, ".github/workflows/ci.yml missing")
        return
    text = workflow.read_text(encoding="utf-8")
    valid = "matrix:" in text and "runs-on:" in text and "scripts/ci" in text
    check.run("workflow", valid, "workflow matrix and CI scripts")


def check_git(check: Check) -> None:
    files = git_output(["ls-files", "-z"]).split("\0")
    forbidden = [path for path in files if path.startswith(("build/", ".venv/"))]
    secret_like = [path for path in files if Path(path).name in {".env", "id_rsa", "credentials.json"}]
    check.run("git-index", not forbidden and not secret_like, "no build, venv, or secret-like tracked files")


def check_test(check: Check) -> None:
    python = ROOT / ".venv/Scripts/python.exe"
    if not python.is_file():
        python = ROOT / ".venv/bin/python"
    if not python.is_file():
        python = Path(sys.executable)
    env = os.environ.copy()
    env["PYTHONPATH"] = str(ROOT / "src")
    result = process([str(python), "-m", "pytest", "-k", "BasicAddition", "-p", "no:cacheprovider"], env)
    check.run("test-BasicAddition", result.returncode == 0, f"exit code {result.returncode}")


def check_package(check: Check) -> None:
    executable = ROOT / ("build/dist/hello.exe" if os.name == "nt" else "build/dist/hello")
    check.run("package-exists", executable.is_file(), str(executable.relative_to(ROOT)))
    if executable.is_file():
        result = process([str(executable)])
        check.run("package-smoke", result.returncode == 0 and result.stdout.strip() == "Hello, World!", f"exact stdout, exit code {result.returncode}")


def check_build(check: Check) -> None:
    check_structure(check)
    check_configuration(check)


def main() -> int:
    check = Check()
    subcommand = sys.argv[1] if len(sys.argv) > 1 else None

    if subcommand == "test":
        check_test(check)
    elif subcommand == "package":
        check_package(check)
    elif subcommand == "build":
        check_build(check)
        executable = ROOT / ("build/dist/hello.exe" if os.name == "nt" else "build/dist/hello")
        if executable.is_file():
            check.run("build-executable", True, str(executable.relative_to(ROOT)))
        else:
            check.run("build-executable", False, "executable missing")
    else:
        check_structure(check)
        check_configuration(check)
        check_workflow(check)
        check_git(check)
        check_test(check)
        check_package(check)

    return 1 if check.failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
