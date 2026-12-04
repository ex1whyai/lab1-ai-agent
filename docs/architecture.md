# Архітектура агента build-engineer

## Призначення

Агент `build-engineer` допомагає пройти лабораторну роботу зі створення кросплатформного Python-проєкту Hello World: від структури вихідного коду до тестів, виконуваного файлу й GitHub Actions CI. Він розділяє ці завдання на skills і prompt-команди, зберігає наявний вміст, не дублює конфігурації під час повторного запуску та повідомляє про помилки замість хибного звіту про успіх.

Агент призначений для таких проблем:

- ручна підготовка однакової структури проєкту, середовища `venv` і тестів;
- відмінності між запуском та збиранням на Windows, Linux і macOS;
- розходження між локальною збіркою, тестами й налаштуванням CI;
- ризик перезапису наявних файлів або приховування помилок під час автоматизації.

## Skills

| Skill | Файл | Відповідальність |
|---|---|---|
| `project-scaffold` | `.github/skills/project-scaffold/SKILL.md` | Створює мінімальну структуру Python-проєкту, `src/hello.py`, README та `.gitignore` |
| `build-and-test` | `.github/skills/build-and-test/SKILL.md` | Описує залежності, pytest, скрипти запуску та збірку PyInstaller |
| `github-actions` | `.github/skills/github-actions/SKILL.md` | Описує workflow CI для Linux, Windows і macOS, який запускає наявні скрипти |

Skills містять спеціалізовані правила виконання. Вони не є окремими етапами оркестрації: відповідні prompt-команди використовують їх для створення чи перевірки файлів.

## Commands

| Command | Prompt-файл | Призначення |
|---|---|---|
| `git-init` | `.github/prompts/git-init.prompt.md` | Перевіряє Git-репозиторій, створює або доповнює `.gitignore`, показує статус і гілку; не виконує `git init`, commit чи push |
| `create-project` | `.github/prompts/create-project.prompt.md` | Запускає `project-scaffold` з `language=python`, `name=hello` |
| `create-build` | `.github/prompts/create-build.prompt.md` | Запускає `build-and-test`, збирає та тестує проєкт на поточній ОС |
| `create-actions` | `.github/prompts/create-actions.prompt.md` | Запускає `github-actions` для створення або оновлення workflow |
| `check` | `.github/prompts/check.prompt.md` | Запускає `scripts/check.py`, показує повний результат і не виконує автоматичних виправлень |
| `init` | `.github/prompts/init.prompt.md` | Оркеструє п'ять команд у визначеному порядку й завершує роботу лише після успішного `check` |

## Дані між етапами

1. **Вхід → структура.** `create-project` передає skill-у `language=python` і `name=hello`. На виході з'являються `src/hello.py`, README, `.gitignore` і каталоги `src/`, `tests/`, `docs/`. Функції `add` і `greet` та точка входу `main` задають контракт, який використовують тести й скрипти.
2. **Структура → збірка та тести.** `create-build` працює з `src/hello.py`. Він налаштовує залежності, `pytest.ini` із `pythonpath = src`, тест `TestBasicAddition`, окремий тест `greet`, скрипти `run.sh`/`run.bat` та CI-скрипти `ci.sh`/`ci.bat`. CI-скрипти створюють `.venv`, запускають pytest і PyInstaller; результатом є `build/dist/hello` або `build/dist/hello.exe`.
3. **Скрипти → workflow.** `create-actions` передає наявні `ci.sh` і `ci.bat` до skill `github-actions`. Workflow задає матрицю runner-ів і викликає відповідний скрипт; логіка встановлення залежностей, тестування та збирання залишається в CI-скриптах. Після збірки workflow завантажує виконуваний файл як артефакт.
4. **Workflow і проєкт → звіт.** `check` запускає `scripts/check.py`. Скрипт перевіряє manifest, skills, commands, структуру файлів, YAML, CI, `.gitignore`, список `git ls-files` і секретоподібні рядки; друкує PASS/FAIL та підсумок, повертаючи `0` лише якщо всі перевірки пройшли.

Команди передають між етапами передусім файли й результати перевірок, а не неявний стан у пам'яті. Шлях і назва проєкту використовуються під час scaffold; наступні етапи читають створені файли та створюють залежні від них build- і CI-файли.

## Відповідність рекомендованій структурі лабораторної

| Рекомендований елемент | Файл або каталог у цій лабораторній | Призначення |
|---|---|---|
| Документація проєкту | `README.md`, `docs/architecture.md`, `docs/ai-log.md` | Опис, архітектура та журнал роботи |
| Вихідний код | `src/hello.py` | Функції Hello World і базова арифметика |
| Тести | `tests/test_basic.py` | Перевірки `TestBasicAddition` і `greet` |
| Залежності застосунку | `requirements.txt` | Runtime-залежності; для Hello World список порожній із коментарем |
| `CMakeLists.txt` / конфігурація збірки | `requirements-dev.txt`, `pytest.ini`, `ci.sh`, `ci.bat` | CMake не використовується: залежності інструментів, налаштування pytest і платформні скрипти виконують відповідні ролі Python-збірки |
| Скрипти запуску вихідного коду | `run.sh`, `run.bat` | Створюють/активують `venv` і запускають Python-код |
| Ігноровані артефакти та секрети | `.gitignore` | Виключає `.venv/`, `build/`, `dist/` та інші тимчасові файли |
| CI | `.github/workflows/ci.yml` | Запускає перевірки на `ubuntu-latest`, `windows-latest`, `macos-latest` і публікує build-артефакт |
| Налаштування AI-агента | `.github/agents/build-engineer.agent.md`, `.github/skills/`, `.github/prompts/` | Роль, спеціалізовані інструкції та команди |
| Автоматична перевірка структури | `scripts/check.py` | Перевірки PASS/FAIL та код завершення для оркестратора |

## Схема взаємодії

```mermaid
flowchart TD
    M["Manifest: build-engineer.agent.md"]
    S["Skills: project-scaffold, build-and-test, github-actions"]
    C["Commands: git-init, create-project, create-build, create-actions, check"]
    O["Orchestrator: init"]
    R["Результат check: PASS/FAIL, підсумок і код завершення"]

    M --> S
    M --> C
    S --> C
    C --> O
    O -->|"1"| GI["git-init"]
    O -->|"2"| CP["create-project"]
    O -->|"3"| CB["create-build"]
    O -->|"4"| CA["create-actions"]
    O -->|"5"| CH["check"]
    GI --> CP --> CB --> CA --> CH --> R
```

Manifest визначає межі агента й перелічує доступні skills та commands. Commands викликають потрібні skills; `init` оркеструє їх послідовно. Після кожного кроку він перевіряє результат, а на першій помилці зупиняється та показує номер/назву кроку, проблему, доступний вивід і наступну безпечну дію. Він не запускає наступні кроки й не виправляє помилку автоматично. Підсумковий успіх можливий лише коли фінальна команда `check` завершилася кодом `0` і всі її перевірки мають статус PASS.
