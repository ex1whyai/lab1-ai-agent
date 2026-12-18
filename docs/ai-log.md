# Журнал взаємодії з AI

Кожна взаємодія записується наприкінці файлу окремим записом із послідовним номером. Довгі дослівні запити розміщуються всередині `<details>`. У журналі фіксуються лише фактично виконані дії та реально запущені перевірки; секрети не записуються.

## Формат запису

```text
## Запис N — РРРР-ММ-ДД ГГ:ХХ
- Гілка:
- Запит (дослівно; довгі запити загорни в <details>):
- Що зробив AI (коротко):
- Змінені файли:
- Перевірка (команди і результат):
- Помилки та виправлення (або «немає»):
- Прийняте рішення (що прийняв, що відхилив, чому):
```

## Запис 1 — 2026-12-07 08:47
- Гілка: `develop`.
- Запит (дослівно; довгі запити загорни в `<details>`):
  <details>
  <summary>Повний запит</summary>

  Ти допомагаєш мені виконати лабораторну №1 «Проєктування AI-агента для автоматизації розробки та CI/CD», варіант 2: мова Python, система запуску venv + скрипти запуску, тестування pytest. Гілка: develop. Це мій ПЕРШИЙ запит, з нього починається журнал взаємодії з AI.

  Зроби:
  1. Створи docs/ai-log.md із заголовком і описом формату запису:
     ## Запис N — РРРР-ММ-ДД ГГ:ХХ
     - Гілка:
     - Запит (дослівно; довгі запити загорни в <details>):
     - Що зробив AI (коротко):
     - Змінені файли:
     - Перевірка (команди і результат):
     - Помилки та виправлення (або «немає»):
     - Прийняте рішення (що прийняв, що відхилив, чому):
  2. Створи .github/copilot-instructions.md з постійними правилами для цього репозиторію:
     - Відповідай українською; ідентифікатори, імена файлів і код англійською.
     - ЖУРНАЛ: після виконання КОЖНОГО мого запиту додавай запис у кінець docs/ai-log.md (append-only, нумерація підряд, дослівний запит). Не вигадуй помилок і результатів: записуй лише те, що реально сталося і що ти реально запустив. Не записуй у журнал паролі, токени, ключі та інші секрети.
     - БЕЗПЕКА: не видаляй файли, не роби git push --force, git reset --hard, переписування історії, не змінюй захист гілок, не роби git push без мого явного дозволу, не створюй і не читай секрети.
     - РОБОТА З ФАЙЛАМИ: перед створенням файлу перевір, чи він існує; існуючі файли не перезаписуй цілком, а змінюй мінімально і показуй diff. Усе має бути ідемпотентним (повторний запуск не дублює рядки й конфігурації).
     - Не приховуй проблеми ручною правкою результату: якщо помилка в інструкціях агента, виправляй інструкції (.github/**) і вказуй це в журналі.
     - Кросплатформність: Windows, Linux, macOS; Python 3.11+; віртуальне середовище в .venv; усі артефакти збірки лише в build/.
     - Після зміни завжди показуй git status і команди перевірки, які ти запускав.
  3. Додай у docs/ai-log.md Запис 1, що описує саме цей запит і твої дії.

  ЛОГ: це перший запис журналу; створи його разом із файлом.
  </details>
- Що зробив AI (коротко): створив журнал взаємодії та постійні інструкції Copilot для репозиторію.
- Змінені файли:
  - `.github/copilot-instructions.md` (створено).
  - `docs/ai-log.md` (створено).
- Перевірка (команди і результат):
  - `git status --short --branch` — гілка `develop`, початковий робочий каталог чистий.
  - `Test-Path -LiteralPath .github\copilot-instructions.md` та `Test-Path -LiteralPath docs\ai-log.md` — обидва файли були відсутні перед створенням.
  - Після створення: `git status --short --branch` — показав нові `.github/` і `docs/` як untracked; `git diff --check` — код 0, без виводу (перевіряє лише відстежувані зміни).
  - `git diff --no-index --check -- NUL .github\copilot-instructions.md` і `git diff --no-index --check -- NUL docs\ai-log.md` — обидві команди повернули код 1 через наявність відмінностей від порожнього вмісту; повідомлень про whitespace-проблеми не було.
  - Перша перевірка заголовка Запису 1 за повним регулярним виразом не знайшла його; вміст файлу був правильний. Перевірку повторено через наявність рядка `## Запис 1` — успішно. Перевірка файлів на кінцеві пробіли — успішно.
  - Перевірки складання/тестів не запускалися: змінено лише документацію та інструкції.
- Помилки та виправлення (або «немає»): початковий регулярний вираз перевірки заголовка не збігся з рядком; використано простішу перевірку наявності заголовка, яка пройшла.
- Прийняте рішення (що прийняв, що відхилив, чому): прийняв вимогу створити початковий запис журналу й постійні інструкції; інших змін до коду чи проєкту не робив.

## Запис 2 — 2026-12-07 08:49
- Гілка: `develop`.
- Запит (дослівно; довгі запити загорни в `<details>`):
  <details>
  <summary>Повний запит</summary>

  Створи README.md і docs/architecture.md.

  README.md: ПІП — Кусмина Артур Андрійович, група КІ-406, лабораторна №1, варіант 2 (Python, venv + скрипт запуску, pytest); короткий опис проєкту (Hello World + AI-агент build-engineer); розділ «Як запустити агента» (VS Code, Copilot Chat, режим Agent, виклик /init); розділ «Як зібрати й запустити проєкт» (посилання на docs/usage.md); структура репозиторію; посилання на docs/architecture.md і docs/ai-log.md. Команди, яких ще не існує, познач як «буде створено агентом».

  docs/architecture.md:
  - які проблеми вирішує агент;
  - які skills використовує (project-scaffold, build-and-test, github-actions) і за що відповідає кожен;
  - які commands доступні (git-init, create-project, create-build, create-actions, check, init);
  - які дані передаються між етапами (мова, назва проєкту, шляхи файлів, результати перевірок);
  - як оркестратор init обробляє помилки (зупинка на першій помилці, чіткий звіт, без прихованих збоїв);
  - таблиця відповідності файлів Copilot ролям з методички: .github/agents/*.agent.md = agent manifest; .github/skills/*/SKILL.md = skills; .github/prompts/*.prompt.md = commands; init.prompt.md = orchestrator; .github/copilot-instructions.md = постійні правила + журнал.
  - схема взаємодії manifest → skills → commands → orchestrator (mermaid або таблиця).

  ЛОГ: додай запис у docs/ai-log.md за правилами copilot-instructions.md.
  </details>
- Що зробив AI (коротко): створив README з описом лабораторної, запуску агента, майбутньої інструкції користувача й структури репозиторію; описав архітектуру агента, skills, commands, потік даних, обробку помилок і відповідність файлів.
- Змінені файли:
  - `README.md` (створено).
  - `docs/architecture.md` (створено).
  - `docs/ai-log.md` (додано цей запис).
- Перевірка (команди і результат):
  - `git status --short --branch` і перевірка `Test-Path` для цільових файлів — гілка `develop`; README, architecture.md, usage.md були відсутні, ai-log.md та copilot-instructions.md існували.
  - PowerShell-перевірка обов'язкових даних README, посилань, позначення майбутніх команд, skills/commands, даних потоку, обробки першої помилки, таблиці ролей і Mermaid-схеми — після корекції критерію варіанта всі перевірки пройшли; кінцевих пробілів не знайдено.
  - Перевірки складання/тестів не запускалися: зміни документаційні.
- Помилки та виправлення (або «немає»): перша перевірка README шукала рядок `варіант 2`, тоді як документ оформлює його як `**Варіант:** 2`; критерій перевірки уточнено відповідно до фактичного оформлення, повторна перевірка пройшла.
- Прийняте рішення (що прийняв, що відхилив, чому): оскільки `docs/usage.md` і команда `/init` ще відсутні, позначив їх як «буде створено агентом», не вигадуючи готові команди запуску.

## Запис 3 — 2026-12-07 08:51
- Гілка: `develop`.
- Запит (дослівно; довгі запити загорни в `<details>`):
  <details>
  <summary>Повний запит</summary>

  Створи .github/agents/build-engineer.agent.md (frontmatter: name, description, tools — за актуальним форматом VS Code Copilot custom agents).

  Manifest повинен містити окремі секції:
  1. Роль і призначення: агент генерує, збирає, тестує та перевіряє кросплатформний проєкт Hello World на Python (venv + скрипти, pytest) і налаштовує GitHub Actions.
  2. Область відповідальності (що робить) і поза нею (що не робить).
  3. Доступні skills: project-scaffold, build-and-test, github-actions (шляхи) і commands: git-init, create-project, create-build, create-actions, check, init.
  4. Порядок роботи: init = git-init → create-project → create-build → create-actions → check; зупинка при першій помилці; звіт у кінці.
  5. Правила роботи з файлами: ідемпотентність, не перезаписувати наявне, показувати diff, build/ і .venv/ не коммітити.
  6. Заборонені дії: видалення файлів, git push --force, reset --hard, переписування історії, зміна захисту гілок, секрети в коді/workflow/журналі, push без дозволу користувача.
  7. Журнал: після кожної дії додавати запис у docs/ai-log.md за форматом із цього файлу.
  8. Критерії успішного завершення (перевірні): існує виконуваний build/dist/hello (hello.exe на Windows) і виводить Hello, World!; тест BasicAddition проходить; `check` завершується без помилок; build/ і .venv/ не в Git; ci.yml містить ubuntu/windows/macos і лише викликає скрипти; повторний init нічого не ламає.

  ЛОГ: додай запис у docs/ai-log.md.
  </details>
- Що зробив AI (коротко): створив manifest `build-engineer` із Copilot frontmatter, відповідальністю, ресурсами, порядком `init`, правилами, обмеженнями, журналюванням і вимірними критеріями завершення.
- Змінені файли:
  - `.github/agents/build-engineer.agent.md` (створено).
  - `docs/ai-log.md` (додано цей запис).
- Перевірка (команди і результат):
  - `git status --short --branch` і перевірка `Test-Path` — гілка `develop`, файл manifest відсутній перед створенням.
  - Переглянуто офіційну документацію VS Code [Custom agent file reference](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference): підтверджено формат `.agent.md`, поля `name`, `description`, `tools` та aliases Copilot `read`, `search`, `edit`, `execute`.
  - PowerShell-перевірка роздільників frontmatter, обов'язкових ключів і aliases, усіх восьми секцій, переліків skills/commands, критеріїв і кінцевих пробілів — пройшла.
  - Перевірки складання/тестів не запускалися: зміна стосується лише manifest і журналу.
- Помилки та виправлення (або «немає»): немає.
- Прийняте рішення (що прийняв, що відхилив, чому): використав підтримувані Copilot aliases як YAML-масив; явно перелічив лише необхідні для читання, пошуку, редагування та запуску команд інструменти.

## Запис 4 — 2026-12-07 09:23
- Гілка: `develop`.
- Запит (дослівно; довгі запити загорни в `<details>`):
  <details>
  <summary>Повний запит</summary>

  Створи три skills у .github/skills/<назва>/SKILL.md (frontmatter: name, description). У КОЖНОМУ skill обов'язкові секції: Призначення і коли застосовувати; Вхідні дані (параметри); Вихідні файли/результати; Кроки; Перевірки; Приклад входу; Очікуваний результат; Типовий сценарій помилки і що робити; Ідемпотентність.

  1. project-scaffold — створює мінімальний Hello World на Python: вхід — мова (Python) і назва проєкту; результат — src/hello/__init__.py, src/hello/main.py (друкує «Hello, World!»), src/hello/__main__.py, tests/, docs/, README (якщо немає), початковий .gitignore (build/, dist/, .venv/, __pycache__/, .pytest_cache/, *.spec, .env). Перевірка: вихідний файл існує і команда запуску `python -m hello` (із PYTHONPATH=src) друкує Hello, World!.

  2. build-and-test — створює систему складання і тести: src/hello/calc.py з функцією add(a, b); tests/test_basic.py із класом TestBasicAddition (тест має вибиратися через `pytest -k BasicAddition`); requirements.txt, requirements-dev.txt (pytest, pyinstaller, pyyaml); pytest.ini (pythonpath = src, testpaths = tests); scripts/run.sh і scripts/run.bat (створюють .venv, ставлять залежності, запускають застосунок); scripts/ci.sh і scripts/ci.bat (створюють .venv, ставлять залежності, запускають pytest, збирають виконуваний файл hello через PyInstaller у build/dist, роблять smoke-запуск виконуваного файла; будь-яка помилка = ненульовий код виходу); scripts/check.py (див. нижче).
  scripts/check.py — лише читає й перевіряє, нічого не змінює (окрім ігнорованих build/ і .venv/): структура агента (manifest має ролі, обмеження, критерії; кожен skill має обов'язкові секції; є всі 6 prompt-файлів; init викликає команди в правильному порядку), конфігурація, збірка, тести (`pytest -k BasicAddition`), валідність ci.yml (YAML + три ОС), `git ls-files` не містить build/, .venv/, секретів. Виводить таблицю PASS/FAIL, ненульовий код при будь-якому FAIL.
  Описати підкоманди: build, test, package.

  3. github-actions — створює .github/workflows/ci.yml: тригери push і pull_request на develop і master; permissions: contents: read; ОДНА job з matrix.os [ubuntu-latest, windows-latest, macos-latest]; кроки: checkout, (за потреби setup-python), запуск scripts/ci.sh (Linux/macOS) або scripts/ci.bat (Windows) через `if: runner.os`, завантаження виконуваного файла як artifact (upload-artifact). У workflow НЕ має бути логіки збірки, лише виклики скриптів, і жодних секретів. Використовуй актуальні мажорні версії actions і поясни, які саме.

  ЛОГ: додай запис у docs/ai-log.md.
  </details>
- Що зробив AI (коротко): створив три skills із YAML frontmatter, усіма обов'язковими секціями, входами, результатами, кроками, перевірками, прикладами, помилками та правилами повторного запуску. У `build-and-test` описав вимоги до скриптів і `check.py`; у `github-actions` задокументував матрицю та major-версії actions.
- Змінені файли:
  - `.github/skills/project-scaffold/SKILL.md` (створено).
  - `.github/skills/build-and-test/SKILL.md` (створено).
  - `.github/skills/github-actions/SKILL.md` (створено).
  - `docs/ai-log.md` (додано цей запис).
- Перевірка (команди і результат):
  - `git status --short --branch` і `Test-Path` — гілка `develop`, три цільові `SKILL.md` були відсутні перед створенням.
  - Переглянуто офіційну документацію VS Code [Agent Skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference): підтверджено YAML frontmatter, обов'язкові `name` і `description`, відповідність `name` батьківському каталогу та підтримку `.github/skills/`.
  - Переглянуто офіційні release-сторінки [checkout](https://github.com/actions/checkout/releases), [setup-python](https://github.com/actions/setup-python/releases), [upload-artifact](https://github.com/actions/upload-artifact/releases); зафіксовано major `v7` для кожної.
  - PowerShell-перевірка всіх трьох frontmatter і дев'яти обов'язкових секцій, переліків вхідних файлів/поведінки та відсутності кінцевих пробілів — пройшла.
  - Перша перевірка деталей workflow не пройшла, бо шукала англійське слово `secrets`, тоді як вимогу викладено українською. Після зміни перевірки на пошук `секрет` PowerShell-перевірка обов'язкових деталей пройшла.
  - Збірку й тести проєкту не запускали: створено лише інструкції skills і запис журналу.
- Помилки та виправлення (або «немає»): початкова текстова перевірка пропустила локалізовану згадку про секрети; виправлено умову перевірки, вміст skill відповідає вимозі не включати секрети.
- Прийняте рішення (що прийняв, що відхилив, чому): описав `build`, `test`, `package` як підкоманди `scripts/check.py`; у workflow закріпив актуальні major `checkout@v7`, `setup-python@v7`, `upload-artifact@v7` і послався на офіційні релізи.

## Запис 5 — 2026-12-07 09:31
- Гілка: `develop`.
- Запит (дослівно; довгі запити загорни в `<details>`):
  <details>
  <summary>Повний запит</summary>

  Створи шість prompt-файлів у .github/prompts/: git-init.prompt.md, create-project.prompt.md, create-build.prompt.md, create-actions.prompt.md, check.prompt.md, init.prompt.md. Frontmatter: description і agent: build-engineer (якщо підтримується поточною версією VS Code). Кожна command має короткі секції: Передумови; Дії; Очікувані файли; Команди перевірки; Повідомлення про помилку; Повторний запуск.

  - git-init: перевіряє, що це git-репозиторій і яка гілка; створює або доповнює .gitignore без дублювання рядків; показує git status. Нічого не видаляє.
  - create-project: викликає skill project-scaffold.
  - create-build: викликає skill build-and-test.
  - create-actions: викликає skill github-actions.
  - check: НІЧОГО не змінює; запускає scripts/check.py (якщо його немає, виконує ті самі перевірки вручну) і повертає звіт PASS/FAIL.
  - init: оркестратор. Спершу перевіряє передумови, потім послідовно: git-init → create-project → create-build → create-actions → check. Після кожного кроку перевіряє результат, при першій помилці ЗУПИНЯЄТЬСЯ і пояснює причину. Завершується підсумковим звітом (що створено, що пропущено, результат check). Не вважає роботу успішною без check.

  Кожна command має бути однозначною, короткою і безпечною при повторному запуску.

  ЛОГ: додай запис у docs/ai-log.md.
  </details>
- Що зробив AI (коротко): створив шість prompt-команд із відповідними frontmatter, обов'язковими секціями, безпечним повторним запуском і послідовним orchestrator; оновив інструкції запуску з урахуванням сумісності prompt-файлів у VS Code.
- Змінені файли:
  - `.github/prompts/git-init.prompt.md` (створено).
  - `.github/prompts/create-project.prompt.md` (створено).
  - `.github/prompts/create-build.prompt.md` (створено).
  - `.github/prompts/create-actions.prompt.md` (створено).
  - `.github/prompts/check.prompt.md` (створено).
  - `.github/prompts/init.prompt.md` (створено).
  - `README.md` (оновлено інструкцію запуску та структуру).
  - `docs/architecture.md` (оновлено статус файлів і сумісність prompt-команд).
  - `docs/ai-log.md` (додано цей запис).
- Перевірка (команди і результат):
  - `git status --short --branch` і `Test-Path` — гілка `develop`, шість цільових prompt-файлів були відсутні перед створенням.
  - Переглянуто офіційну документацію VS Code [Use prompt files in VS Code](https://code.visualstudio.com/docs/agent-customization/prompt-files): підтверджено `agent: build-engineer` як допустиме посилання на custom agent. Також документація зазначає, що prompt-файли виконуються лише у Local harness, який буде вилучений у лютому 2027 року.
  - PowerShell-перевірки frontmatter, шести обов'язкових секцій у кожній команді, порядку `init`, read-only вимоги `check`, `.gitignore` правил і сумісності документації — пройшли.
  - Перевірки складання/тестів проєкту не запускалися: проєктні скрипти ще не створені.
- Помилки та виправлення (або «немає»): немає.
- Прийняте рішення (що прийняв, що відхилив, чому): використав підтримуване поле `agent: build-engineer`. Додав до README й архітектури попередження, що prompt-команди наразі потребують Local harness і не запускаються Copilot harness, щоб не обіцяти непідтримуваний сценарій.

  ## Запис 6 — 2026-12-13 14:36
  - Гілка: `develop`.
  - Запит (дослівно; довгі запити загорни в `<details>`):
    <details>
    <summary>Повний запит</summary>

    Перед створенням гілки feature підготуй develop. Нічого не комить і не пуш.
    1. docs/architecture.md: прибери застарілу примітку «(буде створено агентом)» біля skills; файли .github/skills/*/SKILL.md уже існують. Більше нічого в цьому файлі не змінюй.
    2. Створи .gitattributes: `* text=auto`, `*.sh text eol=lf`, `*.py text eol=lf`, `*.yml text eol=lf`, `*.bat text eol=crlf`.
    3. Онови .github/prompts/git-init.prompt.md: окрім .gitignore, команда перевіряє наявність .gitattributes і лише дописує відсутні рядки без дублювання. Додай це в Дії, Очікувані файли і Команди перевірки (`git check-attr text eol -- scripts/ci.sh scripts/ci.bat`). Решту не змінюй.
    4. Самоперевірка develop: manifest має роль, область відповідальності, правила файлів, заборонені дії, критерії; у кожному з 3 skills є всі обов'язкові секції; 6 prompt-файлів мають 6 секцій, порядок init правильний; README, architecture.md, ai-log.md, copilot-instructions.md існують; посилання між файлами не биті; секретів немає. Виведи таблицю PASS/FAIL. Розбіжності виправ через інструкції.
    5. Покажи `git status --short --branch`.

    ЛОГ: додай запис у docs/ai-log.md.
    </details>
  - Що зробив AI (коротко): прибрав тільки застарілу примітку про skills в архітектурі; створив `.gitattributes`; доповнив `git-init.prompt.md` перевіркою атрибутів; виконав самоперевірки. Виявив биті посилання на відсутній `docs/usage.md`, створив його з чіткою позначкою, що проєктні скрипти ще не згенеровані, та прибрав відповідні застарілі позначки в README.
  - Змінені файли:
    - `.gitattributes` (створено).
    - `.github/prompts/git-init.prompt.md` (додано правила `.gitattributes`, очікуваний файл і перевірку `git check-attr`).
    - `docs/architecture.md` (видалено лише застарілий рядок про ще не створені skills).
    - `docs/usage.md` (створено для усунення битого внутрішнього посилання; відсутність ще не згенерованих скриптів зазначено явно).
    - `README.md` (прибрано позначки про майбутнє створення `docs/usage.md`).
    - `docs/ai-log.md` (додано цей запис).
  - Перевірка (команди і результат):
    - `git status --short --branch` і `git branch --show-current` — гілка `develop`; commit і push не виконувалися.
    - `Test-Path` для потрібних файлів — README, architecture, log, copilot instructions та manifest існують; `.gitattributes` відсутній перед створенням.
    - Перевірка структури manifest, дев'яти обов'язкових секцій кожного з трьох skills, шести секцій кожного з шести prompt-файлів, порядку кроків `init` та наявності обов'язкової документації — PASS.
    - Перевірка внутрішніх Markdown-посилань і файлових посилань на manifest/skills/prompts — після створення `docs/usage.md` PASS.
    - Перевірка п'яти точних правил `.gitattributes` — PASS; `git check-attr text eol -- scripts/ci.sh scripts/ci.bat` показав `text: set`, `eol: lf` для `.sh` і `text: set`, `eol: crlf` для `.bat`.
    - Перевірка відомих форматів credentials/private keys та назв очевидних секретних файлів — збігів не знайдено; вміст файлів, назви яких указують на секрети, не читався.
    - `git ls-files` — `build/` і `.venv/` не відстежуються (список таких шляхів порожній).
    - Дві спроби агрегованої таблиці самоперевірки не виконались через помилки парсингу PowerShell; відповідні перевірки були розділені й успішно виконані окремими командами. Перша команда перевірки шляхів також мала помилку синтаксису PowerShell; повторна перевірка `Test-Path` пройшла.
    - Проєктні збірка й тести не запускалися: скрипти проєкту ще не створені.
  - Помилки та виправлення (або «немає»): виявлено биті README-посилання на відсутній `docs/usage.md`, виправлено створенням документа з чесним статусом майбутніх скриптів; помилки синтаксису в допоміжних командах перевірки виправлено виконанням окремих простіших команд.
  - Прийняте рішення (що прийняв, що відхилив, чому): у `docs/architecture.md` змінено лише вказаний рядок; у prompt змінено тільки кроки, очікувані файли й перевірки, пов'язані з `.gitattributes`. Створив `docs/usage.md`, бо без нього наявні README-посилання були битими; не створював гілку feature, не комітив і не пушив.

## Запис 7 — 2026-12-13 15:37
- Гілка: `develop`.
- Запит (дослівно; довгі запити загорни в `<details>`):
  <details>
  <summary>Повний запит</summary>

  Analyze this codebase and create a .github/copilot-instructions.md file to help future Copilot sessions work effectively in this repository.

  ## What to include

  1. **Build, test, and lint commands** - If they exist. Include how to run a single test, not just the full suite
  2. **High-level architecture** - Focus on the "big picture" that requires reading multiple files to understand
  3. **Key conventions** - Patterns specific to this codebase that aren't obvious from reading a single file

  ## What NOT to include

  - Generic development practices (e.g., "write unit tests", "use meaningful names")
  - Obvious instructions that any developer would know
  - Exhaustive file/directory listings that can be easily discovered
  - Made-up sections like "Tips for Development" unless they exist in actual docs
  - Explanations of why something ISN'T relevant (just omit it)

  ## Integration

  - If .github/copilot-instructions.md already exists, suggest improvements rather than replacing it entirely
  - Incorporate important parts from README.md, CONTRIBUTING.md, or existing instruction files
  - Check for other AI assistant configs and incorporate their important parts:
    - Claude/OpenCode: CLAUDE.md
    - Cursor: .cursorrules, .cursor/rules/
    - Codex/Jules/OpenCode: AGENTS.md
    - Windsurf: .windsurfrules
    - Aider: CONVENTIONS.md, AIDER_CONVENTIONS.md
    - Cline: .clinerules, .cline_rules

  ## MCP Servers

  After creating the file, briefly ask if the user wants to configure any MCP servers relevant to the project type (e.g., Playwright for web projects). If none seem relevant, skip this section entirely - do not explain why MCP servers aren't needed.

  ## Finishing up

  End with a brief summary of what you created and ask if the user wants to adjust anything or add coverage for areas you may have missed. Do not list what you omitted.

  Start by exploring the repository structure.
  </details>
- Що зробив AI (коротко): проаналізував структуру та наявні інструкції; доповнив, а не замінив `.github/copilot-instructions.md` конкретними командами запуску/тесту, архітектурою агента й конвенціями Python/CI.
- Змінені файли:
  - `.github/copilot-instructions.md` (додані розділи про команди, архітектуру та конвенції).
  - `docs/ai-log.md` (додано цей запис).
- Перевірка (команди і результат):
  - `git status --short --branch` — гілка `develop`; перед змінами в інструкціях були вже наявні незакомічені `docs/usage.md`.
  - Переглянуто README, `docs/architecture.md`, `docs/usage.md`, manifest і три skills; пошуком підтверджено відсутність реалізованих `src/`, `tests/`, `scripts/`, pytest-конфігурації та lint-команди.
  - Пошук інших AI-конфігурацій — `CLAUDE.md`, `AGENTS.md`, Cursor, Windsurf, Aider і Cline конфігурацій не знайдено.
  - Перевірка збереження попередніх правил мови, журналу й безпеки, нових команд, порядку оркестрації, кросплатформних конвенцій і відповідності поточній відсутності коду — після виправлення допоміжної перевірки пройшла.
  - Перевірка внутрішніх Markdown-посилань — пройшла.
  - Збірка, тести та lint не запускалися: відповідні проєктні файли/команди ще не існують.
- Помилки та виправлення (або «немає»): перша допоміжна перевірка використала вкладені PowerShell-масиви, через що некоректно сформувала назви перевірок; її замінено перевіркою через ordered dictionary, після чого всі assertions пройшли.
- Прийняте рішення (що прийняв, що відхилив, чому): зберіг усі початкові правила `.github/copilot-instructions.md` і додав лише виведені з README, usage, manifest та skills відомості; команди майбутньої генерації позначив як недоступні до створення відповідних файлів. Попередній Запис 6 журналу виявився з відступом; не змінював його через append-only правило, цей запис має правильний top-level формат і наступний номер.

## Запис 8 — 2026-12-13 16:15
- Гілка: `feature/hello-python`.
- Запит (дослівно; довгі запити загорни в `<details>`):
  <details>
  <summary>Повний запит</summary>

  Додай у docs/ai-log.md окремий запис про помилку. Нічого іншого не змінюй. Факти: у попередньому записі замість нашого .github/prompts/init.prompt.md виконалась вбудована команда VS Code /init (збіг імен), яка доповнила .github/copilot-instructions.md. Я відкотив ці зміни командою git restore .github/copilot-instructions.md. Надалі init запускається через Chat: Run Prompt… (вибрати init із prompt files).

  ЛОГ: додай запис у docs/ai-log.md.
  </details>
- Що зробив AI (коротко): додав цей запис про повідомлену користувачем помилку вибору вбудованої команди VS Code замість prompt-файлу.
- Змінені файли:
  - `docs/ai-log.md` (додано цей запис).
- Перевірка (команди і результат):
  - `git status --short --branch` — поточна гілка `feature/hello-python`.
  - Перевірено заголовки журналу: попередній запис — №7; цей запис продовжує нумерацію як №8.
  - Команду `git restore` цього разу не запускав; відкат зафіксовано зі слів користувача.
- Помилки та виправлення (або «немає»): у попередньому випадку через збіг імен виконалася вбудована команда VS Code `/init`, яка доповнила `.github/copilot-instructions.md`; користувач повідомив, що відкотив її зміни командою `git restore .github/copilot-instructions.md`.
- Прийняте рішення (що прийняв, що відхилив, чому): надалі запускати `init` через **Chat: Run Prompt…**, вибравши `init` серед prompt files; цього разу змінити лише журнал.

## Запис 9 — 2026-12-13
- Гілка: `feature/hello-python`.
- Запит (дослівно; довгі запити загорни в `<details>`):
  <details>
  <summary>Повний запит</summary>

  <attachment id="prompt:init.prompt.md" filePath="c:\\Users\\kurai_sora\\Desktop\\АПКС\\-\\lab1-ai-agent\\.github\\prompts\\init.prompt.md">
  Prompt instructions file:

  # init

  ## Передумови

  - Переконайся, що відкрита коренева папка Git-репозиторію та доступний agent `build-engineer`.
  - Переглянь Git-стан, наявні зміни, необхідні skills і prompts; не перезаписуй зміни користувача.
  - Якщо передумова відсутня, зупинись і повідом її; не імітуй виконання відсутньої команди.

  ## Дії

  Виконуй кроки строго послідовно. Перед кожним кроком прочитай відповідний prompt і виконай саме його інструкції. Після кожного кроку перевір очікуваний результат і зупинись при першій помилці:

  1. `git-init` — прочитай `.github/prompts/git-init.prompt.md`; перевір репозиторій, гілку, `.gitignore` і Git status.
  2. `create-project` — прочитай `.github/prompts/create-project.prompt.md`; перевір початковий пакет і запуск.
  3. `create-build` — прочитай `.github/prompts/create-build.prompt.md`; перевір конфігурацію, тести та скрипти.
  4. `create-actions` — прочитай `.github/prompts/create-actions.prompt.md`; перевір workflow і його відповідність CI-скриптам.
  5. `check` — прочитай `.github/prompts/check.prompt.md`; виконай повну перевірку й зафіксуй PASS/FAIL.

  Не продовжуй після помилки. Не вважай роботу успішною, якщо `check` не був виконаний і не завершився успішно. Наприкінці надай звіт із файлами, результатом кожного кроку, пропущеними кроками, причиною зупинки та результатом `check`. Дотримуйся правил журналювання з `.github/copilot-instructions.md`; записуй лише фактичні дії та перевірки.

  ## Очікувані файли

  - `.gitignore`
  - Файли Hello World-проєкту, тестів, конфігурації та скриптів, визначені відповідними skills.
  - `.github/workflows/ci.yml`
  - `scripts/check.py`
  - Підсумковий звіт із результатом `check`.

  ## Команди перевірки

  - Після кожного кроку — його перевірки з відповідного prompt-файлу.
  - Фінально — `python scripts/check.py` (або read-only fallback з `.github/prompts/check.prompt.md`, якщо checker ще відсутній).
  - Перевір фактичний exit code; лише успішний фінальний `check` дозволяє повідомити, що сценарій пройшов.

  ## Повідомлення про помилку

  На першому невдалому кроці зупинись. Вкажи назву кроку, команду/перевірку, фактичний результат і що не виконувалося далі. Не приховуй помилки, не запускай залежні команди та не формулюй успішний підсумок без успішного `check`.

  ## Повторний запуск

  Перед кожним кроком перечитуй відповідні файли й поточний Git-стан. Повторно виконуй лише ідемпотентні команди з відповідних prompt/skills; не дублюй правила чи конфігурації, не перезаписуй наявні файли та не видаляй артефакти.
  </attachment>
  Follow instructions in #prompt:init.prompt.md
  </details>
- Що зробив AI (коротко): послідовно виконав усі п'ять кроків init-сценарію, створив/ доповнив Git-конфігурації, Python Hello World-пакет, build/test-скрипти, GitHub Actions workflow і read-only checker.
- Змінені файли:
  - `.gitignore` — створено 7 необхідних правил.
  - `src/hello/__init__.py`, `src/hello/main.py`, `src/hello/__main__.py`, `src/hello/calc.py` — створено пакет і додавання.
  - `tests/test_basic.py`, `requirements.txt`, `requirements-dev.txt`, `pytest.ini` — створено тест і конфігурацію.
  - `scripts/run.sh`, `scripts/run.bat`, `scripts/ci.sh`, `scripts/ci.bat`, `scripts/check.py` — створено скрипти.
  - `.github/workflows/ci.yml` — створено matrix workflow.
  - `docs/ai-log.md` — додано цей запис.
- Перевірка (команди і результат):
  - `git rev-parse --show-toplevel` і `git branch --show-current` — корінь репозиторію підтверджено, гілка `feature/hello-python`.
  - `git check-ignore -v` для обов'язкових правил — усі 7 PASS.
  - `.gitattributes` перевірено: усі точні правила text/EOL уже були присутні.
  - `$env:PYTHONPATH = 'src'; python -m hello` — stdout `Hello, World!`, exit code `0`.
  - `scripts/ci.bat` спочатку показав відсутність pytest у системному Python, потім встановив `.venv`-залежності; `pytest -k BasicAddition` пройшов 1 тест. Перша збірка виявила relative-import помилку при PyInstaller entry `src/hello/__main__.py`; точка входу змінена на `src/hello/main.py`, повторна збірка пройшла й створила `build/dist/hello.exe`.
  - `.venv/Scripts/python.exe scripts/check.py test` — PASS `test-BasicAddition`.
  - `.venv/Scripts/python.exe scripts/check.py package` — PASS `package-exists` і `package-smoke`; executable вивів точно `Hello, World!`.
  - PyYAML `BaseLoader` перевірив workflow; тригери, permissions, одна matrix job і три ОС підтверджені.
  - `python scripts/check.py` — exit code `0`; усі 11 пунктів: PASS.
- Помилки та виправлення (або «немає»): системний Python не мав pytest; його запущено через `.venv`. PyInstaller не зміг виконати `__main__.py` через relative import у packaged executable; точку входу виправлено на `main.py` в обох CI-скриптах.
- Прийняте рішення (що прийняв, що відхилив, чому): зберіг усі наявні користувацькі зміни, не змінював README і попередні записи журналу, не робив commit/push. Повторно запускав лише ідемпотентні перевірки і мінімальні доповнення.

## Запис 10 — 2026-12-13 17:43
- Гілка: `feature/hello-python`.
- Запит (дослівно; довгі запити загорни в `<details>`):
  <details>
  <summary>Повний запит</summary>

  Перепиши docs/usage.md реальними командами і оновли README.md. Файли перевір реальним запуском, де можливо, і познач, що саме перевірено.
  usage.md: (1) запуск агента: harness Local, режим Agent, агент build-engineer, виклик init (вбудована команда /init може перехоплювати запуск, тоді Chat: Run Prompt… і вибрати init; запасний варіант — відкрити init.prompt.md і натиснути Run Prompt); (2) локальна перевірка (python scripts/check.py, scripts/ci.sh і scripts/ci.bat); (3) збірка і запуск застосунку (scripts/run.*, build/dist/hello або hello.exe); (4) тести: pytest і pytest -k BasicAddition; (5) де знайти виконувані файли з GitHub Actions (artifacts).
  README.md: прибери позначки «буде створено агентом» для файлів, які тепер існують, і виправ інструкцію запуску агента відповідно до usage.md. Нічого іншого не змінюй.

  ЛОГ: додай запис у docs/ai-log.md.
  </details>
- Що зробив AI (коротко): переписав інструкцію запуску з актуальними командами, способами запуску агента та місцем отримання GitHub Actions artifacts; у README виправив тільки спосіб запуску `init` і прибрав застарілі позначки для наявних `scripts/`, `src/`, `tests/`.
- Змінені файли:
  - `docs/usage.md` (оновлено; файл був untracked до цього запиту).
  - `README.md` (оновлено лише інструкцію агента й позначки структури).
  - `docs/ai-log.md` (додано цей запис).
- Перевірка (команди і результат):
  - `python scripts/check.py` — exit code 0; усі 11 перевірок PASS.
  - `.venv\Scripts\python.exe -m pytest -p no:cacheprovider` і `.venv\Scripts\python.exe -m pytest -k BasicAddition -p no:cacheprovider` — по 1 тесту пройшло.
  - `.venv\Scripts\pytest.exe -p no:cacheprovider` і `.venv\Scripts\pytest.exe -k BasicAddition -p no:cacheprovider` — по 1 тесту пройшло.
  - `.\scripts\run.bat` — exit code 0, вивід `Hello, World!`.
  - `.\scripts\ci.bat` — exit code 0; pytest пройшов, PyInstaller створив Windows executable у `build\dist\`, CI smoke-запуск пройшов.
  - `.\build\dist\hello.exe` — окремий запуск, exit code 0, вивід `Hello, World!`.
  - Перевірки вмісту README/usage, відсутності застарілих placeholders у README й пробілів наприкінці рядків у usage — PASS. `git diff --check` буде виконано після додавання запису.
  - Перевірка GitHub Actions виконання/artifact та запуск `.sh` на Linux/macOS не проводилися.
- Помилки та виправлення (або «немає»): перша допоміжна перевірка документації мала помилку підрахунку результатів; після виправлення знайшла, що в usage не були явно вказані slash-separated шляхи скриптів і executable, їх додано. Інша перевірка кінцевих пробілів виявила наявні пробіли в незмінених рядках README; їх не змінював, бо це поза запитаним обсягом.
- Прийняте рішення (що прийняв, що відхилив, чому): Linux/macOS та віддалений GitHub Actions не оголошено перевіреними; додав окрему примітку про межі фактичного тестування. Не змінював інші секції README чи код проєкту.

## Запис 11 — 2026-12-18 17:01
- Гілка: `feature/hello-python`.
- Запит (дослівно; довгі запити загорни в `<details>`):
  <details>
  <summary>Повний запит</summary>

  ```
  Підготуй опис для pull request з назвою lab1/finish (feature/hello-python → develop). Структура: що зроблено; структура агента; як відтворити (запуск init); результати локальних перевірок (з реальним виводом); посилання-плейсхолдери на успішні запуски GitHub Actions для ubuntu/windows/macos (я підставлю URL); посилання на docs/ai-log.md і docs/architecture.md; чекліст вимог методички. Нічого не вигадуй: якщо чогось не перевірено, познач це.

  ЛОГ: додай запис у docs/ai-log.md.
  ```
  </details>
- Що зробив AI (коротко): перевірив вміст гілки та виконав актуальні локальні перевірки для підготовки опису PR; сформував текст опису з явними місцями для URL GitHub Actions, не створюючи PR і не виконуючи push.
- Змінені файли:
  - `docs/ai-log.md` (додано цей запис).
- Перевірка (команди і результат):
  - `git status --short --branch` та `git branch --show-current` — `feature/hello-python`, worktree чистий до додавання цього запису.
  - `python scripts/check.py` — exit code 0; вивід:
    ```text
    PASS structure - required files present
    PASS prompts - six prompt files present
    PASS init-order - ordered init steps
    PASS gitignore - ignore rules present
    PASS pytest-config - pythonpath/testpaths
    PASS dev-dependencies - requirements-dev.txt
    PASS workflow - workflow matrix and CI scripts
    PASS git-index - no build, venv, or secret-like tracked files
    PASS test-BasicAddition - exit code 0
    PASS package-exists - build\dist\hello.exe
    PASS package-smoke - exact stdout, exit code 0
    ```
  - `.\.venv\Scripts\pytest.exe -v -p no:cacheprovider` — `tests/test_basic.py::TestBasicAddition::test_adds_numbers PASSED`, `1 passed in 0.08s`.
  - `.\scripts\ci.bat` — exit code 0; pytest: `1 passed in 0.07s`; PyInstaller: `Build complete! The results are available in: ...\build\dist`.
  - `.\build\dist\hello.exe` — exit code 0, stdout `Hello, World!`.
  - `git log --oneline develop..HEAD` — чотири коміти на source branch; `git diff --stat develop...HEAD` — 18 файлів, 566 insertions(+), 4 deletions(-).
  - GitHub Actions для ubuntu/windows/macos віддалено не запускали й URLs не перевіряли; Linux/macOS скрипти локально не запускали.
- Помилки та виправлення (або «немає»): немає.
- Прийняте рішення (що прийняв, що відхилив, чому): підготувати опис для ручного створення PR, залишити GitHub Actions URLs як placeholders і не заявляти про неперевірені платформи чи віддалені CI-запуски.

## Запис 12 — 2026-12-18
- Гілка: `feature/hello-python`.
- Запит (дослівно): `Follow instructions in #prompt:init.prompt.md`
- Що зробив AI (коротко): послідовно перевірив кроки `git-init` і `create-project`; зупинився на першій помилці в `create-build` згідно з orchestrator.
- Змінені файли:
  - `docs/ai-log.md` (додано цей запис; попередній вміст і наявні зміни збережені).
- Перевірка (команди і результат):
  - `git rev-parse --show-toplevel` — `C:/Users/kurai_sora/Desktop/АПКС/-/lab1-ai-agent`.
  - `git branch --show-current` — `feature/hello-python`.
  - `git status --short --branch` — гілка `feature/hello-python`; наявна зміна `M docs/ai-log.md` збережена.
  - `git check-ignore -v -- build/ dist/ .venv/ __pycache__/ .pytest_cache/ '*.spec' .env` — усі цільові правила підтверджені.
  - `git check-attr text eol -- scripts/ci.sh scripts/ci.bat` — `.sh` має `text: set`, `eol: lf`; `.bat` має `text: set`, `eol: crlf`.
  - `$env:PYTHONPATH = 'src'; python -m hello` — stdout `Hello, World!`, exit code 0.
  - `python -m pytest -k BasicAddition` — exit code 1; активний Python повідомив `No module named pytest`.
- Результат кроків: `git-init` — PASS; `create-project` — PASS; `create-build` — FAIL; `create-actions` — пропущено; `check` — пропущено.
- Помилки та виправлення: на `create-build` не встановлено залежність `pytest` у активному Python. Зупинився, не запускав залежні перевірки.
- Підсумковий `python scripts/check.py`: не запускався, оскільки сценарій вимагає зупинитися після першої помилки.
