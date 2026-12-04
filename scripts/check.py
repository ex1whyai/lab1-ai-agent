"""Перевіряє структуру, CI, збірку, Git-ігнорування та секретоподібні рядки.

Запуск із кореня проєкту: `python scripts/check.py`.
Скрипт читає відстежувані файли та запускає платформний CI-скрипт; він не
редагує їх. CI може створити звичайні згенеровані файли у build/ і .venv/.
"""

from __future__ import annotations

import hashlib
import os
import re
import stat
import subprocess
import sys
from pathlib import Path, PurePosixPath


ROOT = Path(__file__).resolve().parents[1]
RESULTS: list[tuple[bool, str]] = []

SECRET_TOKEN_PATTERNS = (
    re.compile(r"\bghp_[A-Za-z0-9]{20,}\b"),
    re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b"),
)
SECRET_ASSIGNMENT_PATTERN = re.compile(
    r"""(?i)\b(password|token)\s*=\s*(?:"(?![\s,])([^"\r\n]+)"|'(?![\s,])([^'\r\n]+)'|([^\s#"',]+))"""
)
PLACEHOLDER_VALUES = {
    "changeme",
    "example",
    "placeholder",
    "redacted",
    "xxx",
    "your_password",
    "your_token",
}


def report(passed: bool, message: str) -> None:
    """Print one check result and save it for the final summary."""
    RESULTS.append((passed, message))
    label = "PASS" if passed else "FAIL"
    print(f"{label}: {message}")


def read_text(path: Path) -> str:
    """Read a UTF-8 text file, accepting an optional BOM."""
    return path.read_text(encoding="utf-8-sig")


def markdown_headings(text: str) -> list[str]:
    """Return Markdown heading titles without their leading hashes."""
    headings = []
    for line in text.splitlines():
        match = re.match(r"^\s*#{1,6}\s+(.+?)\s*#*\s*$", line)
        if match:
            headings.append(match.group(1).strip())
    return headings


def tracked_paths() -> list[str]:
    """Get repository paths from Git, or raise with its diagnostic."""
    result = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        detail = result.stderr.strip() or f"git exited with {result.returncode}"
        raise RuntimeError(detail)
    return [path for path in result.stdout.split("\0") if path]


def tracked_snapshot() -> dict[str, str]:
    """Hash tracked file contents to detect changes caused by the CI run."""
    snapshot = {}
    for relative_path in tracked_paths():
        path = ROOT / relative_path
        if path.is_symlink():
            contents = os.readlink(path).encode("utf-8", errors="replace")
            mode = stat.S_IMODE(path.lstat().st_mode)
        elif path.is_file():
            contents = path.read_bytes()
            mode = stat.S_IMODE(path.stat().st_mode)
        else:
            contents = b"<missing-or-non-file>"
            mode = None
        snapshot[relative_path] = f"{hashlib.sha256(contents).hexdigest()}:{mode}"
    return snapshot


def check_agent_manifest() -> None:
    path = ROOT / ".github/agents/build-engineer.agent.md"
    required_phrases = (
        "Роль і призначення",
        "Заборонені дії",
        "Критерії успішного завершення",
    )
    if not path.is_file():
        report(False, "Перевірка 1: відсутній .github/agents/build-engineer.agent.md.")
        return
    try:
        text = read_text(path).casefold()
    except (OSError, UnicodeError) as error:
        report(False, f"Перевірка 1: маніфест агента не читається ({error}).")
        return
    missing = [phrase for phrase in required_phrases if phrase.casefold() not in text]
    if missing:
        report(False, "Перевірка 1: у маніфесті відсутні згадки: " + ", ".join(missing) + ".")
    else:
        report(True, "Перевірка 1: маніфест агента містить роль, заборонені дії та критерії завершення.")


def check_skills() -> None:
    skill_names = ("project-scaffold", "build-and-test", "github-actions")
    required_sections = ("Коли застосовувати", "Вхід", "Вихід", "Перевірки", "Типова помилка")
    problems = []
    for name in skill_names:
        path = ROOT / ".github/skills" / name / "SKILL.md"
        if not path.is_file():
            problems.append(f"{path.relative_to(ROOT)} відсутній")
            continue
        try:
            headings = [heading.casefold() for heading in markdown_headings(read_text(path))]
        except (OSError, UnicodeError) as error:
            problems.append(f"{path.relative_to(ROOT)} не читається ({error})")
            continue
        missing = [
            section
            for section in required_sections
            if not any(heading.startswith(section.casefold()) for heading in headings)
        ]
        if missing:
            problems.append(f"{path.relative_to(ROOT)}: немає розділів {', '.join(missing)}")
    if problems:
        report(False, "Перевірка 2: " + "; ".join(problems) + ".")
    else:
        report(True, "Перевірка 2: усі три skills існують і мають потрібні розділи.")


def check_prompt_files() -> None:
    names = ("git-init", "create-project", "create-build", "create-actions", "check", "init")
    missing = [
        f".github/prompts/{name}.prompt.md"
        for name in names
        if not (ROOT / ".github/prompts" / f"{name}.prompt.md").is_file()
    ]
    if missing:
        report(False, "Перевірка 3: відсутні prompt-файли: " + ", ".join(missing) + ".")
    else:
        report(True, "Перевірка 3: усі шість prompt-файлів існують.")


def check_init_order() -> None:
    path = ROOT / ".github/prompts/init.prompt.md"
    if not path.is_file():
        report(False, "Перевірка 4: відсутній .github/prompts/init.prompt.md.")
        return
    try:
        text = read_text(path)
    except (OSError, UnicodeError) as error:
        report(False, f"Перевірка 4: init.prompt.md не читається ({error}).")
        return

    commands = ("git-init", "create-project", "create-build", "create-actions", "check")
    positions = []
    for command in commands:
        match = re.search(
            rf"(?<![\w-]){re.escape(command)}(?![\w-])",
            text,
            flags=re.IGNORECASE,
        )
        if not match:
            report(False, f"Перевірка 4: init.prompt.md не згадує команду {command}.")
            return
        positions.append(match.start())
    if positions != sorted(positions):
        report(False, "Перевірка 4: команди в init.prompt.md наведені не в потрібному порядку.")
    else:
        report(True, "Перевірка 4: init.prompt.md перелічує всі п'ять команд у потрібному порядку.")


def check_project_files() -> None:
    required_paths = (
        "src/hello.py",
        "tests/test_basic.py",
        "ci.sh",
        "ci.bat",
        "pytest.ini",
    )
    missing = [name for name in required_paths if not (ROOT / name).is_file()]
    if missing:
        report(False, "Перевірка 5: відсутні файли: " + ", ".join(missing) + ".")
    else:
        report(True, "Перевірка 5: вихідний файл, тести, CI-скрипти та pytest.ini існують.")


def walk_yaml_values(value):
    """Yield mapping keys and scalar values from parsed YAML."""
    if isinstance(value, dict):
        for key, child in value.items():
            yield str(key)
            yield from walk_yaml_values(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk_yaml_values(child)
    elif value is not None:
        yield str(value)


def collect_run_commands(value) -> list[str]:
    """Collect values of YAML keys named `run`."""
    commands = []
    if isinstance(value, dict):
        for key, child in value.items():
            if key == "run":
                if isinstance(child, str):
                    commands.append(child)
                elif isinstance(child, list):
                    commands.extend(str(item) for item in child)
            commands.extend(collect_run_commands(child))
    elif isinstance(value, list):
        for child in value:
            commands.extend(collect_run_commands(child))
    return commands


def check_workflow() -> None:
    path = ROOT / ".github/workflows/ci.yml"
    if not path.is_file():
        report(False, "Перевірка 6: відсутній .github/workflows/ci.yml.")
        return
    try:
        text = read_text(path)
    except (OSError, UnicodeError) as error:
        report(False, f"Перевірка 6: ci.yml не читається ({error}).")
        return
    try:
        import yaml
    except ImportError:
        report(False, "Перевірка 6: неможливо перевірити YAML — PyYAML не встановлений.")
        return
    try:
        document = yaml.load(text, Loader=yaml.BaseLoader)
    except yaml.YAMLError as error:
        report(False, f"Перевірка 6: ci.yml має невалідний YAML ({error}).")
        return

    values = set(walk_yaml_values(document))
    required_runners = ("ubuntu-latest", "windows-latest", "macos-latest")
    missing_runners = [runner for runner in required_runners if runner not in values]
    run_commands = "\n".join(collect_run_commands(document))
    missing_scripts = [script for script in ("ci.sh", "ci.bat") if script not in run_commands]
    problems = []
    if missing_runners:
        problems.append("у workflow немає runner-ів " + ", ".join(missing_runners))
    if missing_scripts:
        problems.append("у run-кроках немає запуску " + ", ".join(missing_scripts))
    if problems:
        report(False, "Перевірка 6: YAML читається, але " + "; ".join(problems) + ".")
    else:
        report(True, "Перевірка 6: YAML валідний, має всі три ОС та запускає ci.sh і ci.bat.")


def decode_output(output) -> str:
    """Convert captured process output to text for diagnostics."""
    if output is None:
        return ""
    if isinstance(output, bytes):
        return output.decode(errors="replace")
    return output


def redact_sensitive_values(text: str) -> str:
    """Redact secret-shaped values before displaying subprocess output."""
    for pattern in SECRET_TOKEN_PATTERNS:
        text = pattern.sub("<redacted>", text)
    return SECRET_ASSIGNMENT_PATTERN.sub(
        lambda match: f"{match.group(1)}=<redacted>",
        text,
    )


def check_ci_execution() -> None:
    is_windows = os.name == "nt"
    script = "ci.bat" if is_windows else "ci.sh"
    executable = ROOT / script
    artifact = ROOT / ("build/dist/hello.exe" if is_windows else "build/dist/hello")
    if not executable.is_file():
        report(False, f"Перевірка 7: {script} відсутній; CI не запускався.")
        return

    command = (
        [os.environ.get("COMSPEC", "cmd.exe"), "/d", "/c", script]
        if is_windows
        else ["bash", script]
    )
    try:
        before = tracked_snapshot()
    except (OSError, RuntimeError) as error:
        report(
            False,
            f"Перевірка 7: не вдалося зафіксувати відстежувані файли ({error}); CI не запускався.",
        )
        return

    try:
        result = subprocess.run(
            command,
            cwd=ROOT,
            capture_output=True,
            text=True,
            errors="replace",
            timeout=900,
            check=False,
        )
        stdout = result.stdout
        stderr = result.stderr
        return_code = result.returncode
    except FileNotFoundError as error:
        report(False, f"Перевірка 7: не вдалося запустити {script} ({error}).")
        return
    except subprocess.TimeoutExpired as error:
        stdout = decode_output(error.stdout)
        stderr = decode_output(error.stderr)
        return_code = None
        timeout_message = "CI перевищив ліміт очікування 900 секунд."
    except OSError as error:
        report(False, f"Перевірка 7: помилка запуску {script} ({error}).")
        return
    else:
        timeout_message = ""

    problems = []
    if return_code != 0:
        problems.append(
            timeout_message
            if return_code is None
            else f"{script} завершився з кодом {return_code}"
        )
    if not artifact.is_file():
        problems.append(f"не створено {artifact.relative_to(ROOT)}")
    combined_output = stdout + "\n" + stderr
    if "TestBasicAddition" not in combined_output or not re.search(
        r"\bPASSED\b", combined_output, flags=re.IGNORECASE
    ):
        problems.append("у виводі немає підтвердження проходження TestBasicAddition")

    try:
        after = tracked_snapshot()
    except (OSError, RuntimeError) as error:
        problems.append("не вдалося перевірити відстежувані файли після запуску: " + str(error))
    else:
        changed = sorted(
            path
            for path in set(before) | set(after)
            if before.get(path) != after.get(path)
        )
        if changed:
            problems.append("CI змінив відстежувані файли: " + ", ".join(changed))

    if problems:
        details = "Перевірка 7: " + "; ".join(problems) + "."
        details += "\nВивід CI stdout:\n" + (redact_sensitive_values(stdout).rstrip() or "(порожній)")
        details += "\nВивід CI stderr:\n" + (redact_sensitive_values(stderr).rstrip() or "(порожній)")
        report(False, details)
    else:
        report(
            True,
            f"Перевірка 7: {script} завершився з кодом 0, артефакт існує, TestBasicAddition пройшов; відстежувані файли не змінено.",
        )


def check_tracked_paths() -> None:
    try:
        paths = tracked_paths()
    except (OSError, RuntimeError) as error:
        report(False, f"Перевірка 8: git ls-files не виконався ({error}).")
        return
    forbidden_prefixes = ("build/", ".venv/", "dist/")
    forbidden = []
    for path in paths:
        normalized = path.replace("\\", "/")
        if normalized.startswith(forbidden_prefixes):
            forbidden.append(path)
        if PurePosixPath(normalized).name == ".env":
            forbidden.append(path)
    if forbidden:
        report(False, "Перевірка 8: заборонені відстежувані шляхи: " + ", ".join(sorted(set(forbidden))) + ".")
    else:
        report(True, "Перевірка 8: build/, .venv/, dist/ і файли .env не відстежуються Git.")


def check_gitignore() -> None:
    path = ROOT / ".gitignore"
    if not path.is_file():
        report(False, "Перевірка 9: .gitignore відсутній.")
        return
    try:
        lines = {line.strip() for line in read_text(path).splitlines()}
    except (OSError, UnicodeError) as error:
        report(False, f"Перевірка 9: .gitignore не читається ({error}).")
        return
    missing = [entry for entry in ("build/", ".venv/") if entry not in lines]
    if missing:
        report(False, "Перевірка 9: у .gitignore бракує " + ", ".join(missing) + ".")
    else:
        report(True, "Перевірка 9: .gitignore містить build/ і .venv/.")


def is_placeholder(value: str) -> bool:
    normalized = value.strip().strip("\"'").casefold()
    return (
        not normalized
        or normalized in PLACEHOLDER_VALUES
        or normalized.startswith(("your_", "your-"))
        or normalized.startswith(("${", "<"))
        or normalized in {"***", "..."}
    )


def check_for_secrets() -> None:
    try:
        paths = tracked_paths()
    except (OSError, RuntimeError) as error:
        report(False, f"Перевірка 10: неможливо переглянути відстежувані файли ({error}).")
        return

    findings = []
    read_errors = []
    for relative_path in paths:
        path = ROOT / relative_path
        try:
            if path.is_symlink():
                contents = os.readlink(path)
            elif path.is_file():
                contents = path.read_bytes().decode("utf-8", errors="replace")
            else:
                continue
        except OSError as error:
            read_errors.append(f"{relative_path} ({error})")
            continue

        for line_number, line in enumerate(contents.splitlines(), start=1):
            has_secret = any(pattern.search(line) for pattern in SECRET_TOKEN_PATTERNS)
            assignment = SECRET_ASSIGNMENT_PATTERN.search(line)
            if assignment:
                value = next((group for group in assignment.groups()[1:] if group is not None), "")
                has_secret = has_secret or not is_placeholder(value)
            if has_secret:
                findings.append(f"{relative_path}:{line_number}")

    if read_errors:
        report(False, "Перевірка 10: не вдалося прочитати відстежувані файли: " + ", ".join(read_errors) + ".")
    elif findings:
        report(
            False,
            "Перевірка 10: виявлено рядки, схожі на секрети, у " + ", ".join(findings) + "; значення не виводяться.",
        )
    else:
        report(True, "Перевірка 10: у відстежуваних файлах не знайдено секретоподібних рядків.")


def main() -> int:
    """Run all project checks and return 1 if any check fails."""
    checks = (
        check_agent_manifest,
        check_skills,
        check_prompt_files,
        check_init_order,
        check_project_files,
        check_workflow,
        check_ci_execution,
        check_tracked_paths,
        check_gitignore,
        check_for_secrets,
    )
    for check in checks:
        check()

    failed = sum(not passed for passed, _ in RESULTS)
    passed = len(RESULTS) - failed
    print(f"Підсумок: PASS={passed}, FAIL={failed}, всього={len(RESULTS)}.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
