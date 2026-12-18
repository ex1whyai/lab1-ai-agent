# Інструкція запуску

Виконуйте команди з кореня репозиторію. Нижче окремо позначено перевірки, які були фактично запущені, та ті, що залишаються неперевіреними на інших ОС або віддалено.

## 1. Запуск агента

1. Відкрийте репозиторій у VS Code та перейдіть у Chat view.
2. Виберіть harness **Local**, режим **Agent** і custom agent `build-engineer`.
3. Запустіть prompt `init`. Якщо `/init` запускає вбудовану команду VS Code, а не prompt-файл, відкрийте **Chat: Run Prompt…** і виберіть `init` серед prompt files.
4. Запасний спосіб: відкрийте `.github/prompts/init.prompt.md` і натисніть **Run Prompt**.

`init` послідовно виконує `git-init` → `create-project` → `create-build` → `create-actions` → `check` і має зупинитися при першій помилці. Не вважайте сценарій успішним, якщо фінальний `check` не пройшов.

## 2. Локальна перевірка

Спершу виконайте CI-скрипт для своєї ОС. Він запускає pytest, збирає застосунок у `build/dist/` і перевіряє packaged executable:

**Windows (PowerShell):**

```powershell
.\scripts\ci.bat
```

**Linux/macOS:**

```sh
sh scripts/ci.sh
```

Це відповідно Windows-скрипт `scripts/ci.bat` і POSIX-скрипт `scripts/ci.sh`.

Після успішної збірки запустіть структурну та інтеграційну перевірку:

```text
python scripts/check.py
```

`check.py` також перевіряє наявність executable та його smoke-запуск, тому на чистому checkout спочатку запустіть CI-скрипт. Він не збирає executable самостійно.

## 3. Запуск застосунку й виконуваного файла

Скрипти запуску створюють `.venv`, встановлюють залежності й запускають модуль Hello World:

**Windows (PowerShell):**

```powershell
.\scripts\run.bat
```

**Linux/macOS:**

```sh
sh scripts/run.sh
```

Використовуються відповідно Windows-скрипт `scripts/run.bat` і POSIX-скрипт `scripts/run.sh`.

Після успішного CI-запуску зібраний файл розташований у `build/dist/`:

Стандартний шлях — `build/dist/hello`; у Windows файл має розширення `.exe` (`build/dist/hello.exe`).

**Windows:**

```powershell
.\build\dist\hello.exe
```

**Linux/macOS:**

```sh
./build/dist/hello
```

Очікуваний вивід: `Hello, World!`.

## 4. Тести

Після запуску `run.*` або `ci.*` pytest доступний у `.venv`.

**Windows (PowerShell):**

```powershell
.\.venv\Scripts\pytest.exe
.\.venv\Scripts\pytest.exe -k BasicAddition
```

**Linux/macOS** (після активації віртуального середовища):

```sh
source .venv/bin/activate
pytest
pytest -k BasicAddition
```

## 5. Executable з GitHub Actions

Відкрийте репозиторій на GitHub → **Actions** → виберіть успішний запуск workflow **CI** → відкрийте його run summary → у секції **Artifacts** завантажте artifact `hello-<назва-ОС>`. Workflow створює окремий artifact для кожної ОС матриці; executable для Windows має назву `hello.exe`, для Linux/macOS — `hello`.

## Статус перевірок

**Перевірено локально на Windows 11, Python 3.15.2 (2026-12-13):**

- `python scripts/check.py` — exit code 0, усі 11 перевірок PASS.
- `.venv\Scripts\python.exe -m pytest -p no:cacheprovider` — 1 тест пройшов.
- `.venv\Scripts\python.exe -m pytest -k BasicAddition -p no:cacheprovider` — 1 тест пройшов.
- `.venv\Scripts\pytest.exe -p no:cacheprovider` та `.venv\Scripts\pytest.exe -k BasicAddition -p no:cacheprovider` — по 1 тесту пройшло.
- `scripts\run.bat` — exit code 0, вивід `Hello, World!`.
- `scripts\ci.bat` — exit code 0; pytest пройшов, executable зібрано та smoke-запуск CI пройшов.
- `build\dist\hello.exe` — запущено окремо, exit code 0, вивід `Hello, World!`.

**Не перевірено в цьому запуску:** `scripts/ci.sh`, `scripts/run.sh` на Linux/macOS та завантаження artifact з реального GitHub Actions run. Сам факт наявності workflow не підтверджує виконання віддаленого CI.
