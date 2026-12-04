# Журнал взаємодії з AI

## 1. Додавання обов'язкового журналювання запитів
- Дата: 2026-12-04
- Запит: Створи файл .github/copilot-instructions.md з обов'язковим правилом для цього репозиторію: після виконання кожного мого запиту ти дописуєш в кінець файлу docs/ai-log.md новий запис українською за шаблоном:

## N. Короткий заголовок кроку
- Дата:
- Запит: (мій запит дослівно)
- Відповідь (коротко): що ти згенерував або змінив
- Створені/змінені файли:
- Помилки: (якщо були)
- Рішення: (що прийнято, що змінено й чому)

Правила: нумерація продовжує попередню; наявні записи не видаляти і не змінювати; якщо docs/ai-log.md не існує, створити його із заголовком "# Журнал взаємодії з AI". У лог не записувати токени, паролі й інші секрети.
- Відповідь (коротко): Створено інструкції Copilot і журнал взаємодії з першим записом.
- Створені/змінені файли: `.github/copilot-instructions.md`, `docs/ai-log.md`
- Помилки: Немає.
- Рішення: Оскільки файлів раніше не було, створено їх; журнал розпочато з номера 1 та заголовка, який визначив користувач.

## 2. Створення агента build-engineer
- Дата: 2026-12-04
- Запит: Створи файл .github/agents/build-engineer.agent.md: кастомний агент GitHub Copilot з назвою build-engineer.

Контекст: це лабораторна робота. Агент має за командою генерувати, збирати, тестувати і перевіряти кросплатформний проєкт Hello World на Python (venv + скрипти запуску, pytest) та CI на GitHub Actions для Windows, Linux і macOS.

Manifest має містити такі розділи:
1. Роль і призначення.
2. Область відповідальності (що агент робить і чого не робить).
3. Правила роботи з файлами: нічого не видаляти й не перезаписувати без потреби; перед створенням файлу перевіряти, чи він існує; повторний запуск не дублює рядки й конфігурації; створювати тільки файли з узгодженої структури.
4. Заборонені дії: видаляти файли, git push --force, переписувати історію Git, публікувати секрети, змінювати захист гілок, читати чи просити токени й паролі, комітити build/, .venv/ та секрети.
5. Доступні skills: project-scaffold, build-and-test, github-actions (шляхи .github/skills/<назва>/SKILL.md).
6. Доступні commands: git-init, create-project, create-build, create-actions, check, init (шляхи .github/prompts/<назва>.prompt.md).
7. Порядок роботи: оркестратор init запускає git-init, create-project, create-build, create-actions, check; зупиняється на першій помилці.
8. Критерії успішного завершення: усі файли на місці; ci.sh / ci.bat збирають виконуваний файл hello у build/dist/; тест TestBasicAddition проходить; ci.yml містить ubuntu-latest, windows-latest, macos-latest; build/ і .venv/ не під Git; команда check завершується без помилок.

Не покладайся на неявні припущення, пиши конкретно. Мова тексту: українська, ідентифікатори й назви файлів англійською.
- Відповідь (коротко): Створено маніфест агента build-engineer з визначеними обов'язками, обмеженнями, командами, skills, послідовністю ініціалізації та критеріями перевірки.
- Створені/змінені файли: `.github/agents/build-engineer.agent.md`, `docs/ai-log.md`
- Помилки: Немає.
- Рішення: Уточнено очікуваний результат збірки для Windows (`hello.exe`) та інших платформ (`hello`); додано умови зупинки, перевірки доступності команд/skills і звітування про неперевірені критерії, щоб уникнути неявних припущень.

## 3. Створення skill project-scaffold
- Дата: 2026-12-04
- Запит: Створи skill .github/skills/project-scaffold/SKILL.md. Файл має починатися з YAML front matter (name: project-scaffold, description: ...).

Призначення: створення мінімального Hello World-проєкту на Python з README, структурою каталогів і початковим .gitignore.

Обов'язкові розділи: "Коли застосовувати", "Вхід" (з прикладом), "Вихід", "Перевірки", "Типова помилка та дії".

Вхід: мова (python) і назва проєкту (за замовчуванням hello). Приклад: language=python, name=hello.

Вихід (створити лише якщо файл ще не існує):
- каталоги src/, tests/, docs/;
- src/hello.py: функція add(a, b), функція greet(name="World") що повертає "Hello, World!", та функція main(), яка друкує greet(); блок if __name__ == "__main__": main();
- README.md (якщо існує, лише доповнити, не перезаписувати);
- .gitignore з рядками: .venv/, build/, dist/, __pycache__/, .pytest_cache/, *.spec, .env (додавати лише відсутні рядки).

Перевірки: файл src/hello.py існує; команда запуску "python src/hello.py" друкує "Hello, World!".

Типова помилка: файл уже існує, тоді не перезаписувати, а повідомити й пропустити. Також опиши випадок, коли python недоступний (спробувати python3 або py -3).
- Відповідь (коротко): Створено інструкцію skill для безпечного і повторюваного scaffolding мінімального Python Hello World-проєкту.
- Створені/змінені файли: `.github/skills/project-scaffold/SKILL.md`, `docs/ai-log.md`
- Помилки: Немає.
- Рішення: Описано створення лише відсутніх файлів, доповнення README та .gitignore без дублікатів, обробку наявного коду й перевірку через python, python3 або py -3.

## 4. Створення skill build-and-test
- Дата: 2026-12-04
- Запит: Створи skill .github/skills/build-and-test/SKILL.md з YAML front matter (name: build-and-test, description: ...).

Призначення: створення системи складання й тестування для Python-проєкту (venv + скрипти запуску, pytest, PyInstaller).

Обов'язкові розділи: "Коли застосовувати", "Вхід" (з прикладом), "Вихід", "Перевірки", "Типова помилка та дії". Можна розділити на підкроки: залежності, тест, скрипти.

Вихід (створювати лише відсутні файли, не дублювати вміст):
- requirements.txt (порожній з коментарем) і requirements-dev.txt (pytest, pyinstaller, pyyaml);
- pytest.ini з pythonpath = src і testpaths = tests;
- tests/test_basic.py: клас TestBasicAddition з методом test_basic_addition (assert add(2, 3) == 5) та окремий тест для greet;
- ci.sh (Linux/macOS): створює .venv, активує, ставить залежності з requirements-dev.txt, запускає python -m pytest -v, збирає виконуваний файл командою pyinstaller --onefile --name hello --distpath build/dist --workpath build/work --specpath build src/hello.py, запускає build/dist/hello і перевіряє, що вивід містить "Hello, World!"; завершується з ненульовим кодом при будь-якій помилці (set -e);
- ci.bat (Windows): те саме, з урахуванням .venv\Scripts\activate і hello.exe, з перевіркою errorlevel після кожного кроку;
- run.sh і run.bat: запускають програму з вихідного коду з venv.

Перевірки: локальний запуск ci.sh (або ci.bat) завершується кодом 0; існує build/dist/hello (або hello.exe); тест TestBasicAddition проходить.

Типові помилки та дії: python чи python3 недоступний; activate має різний шлях на Windows і Linux; pytest не знаходить модуль hello (перевірити pytest.ini); ci.sh не має прав на виконання (запускати як bash ci.sh).
- Відповідь (коротко): Створено інструкцію skill для залежностей, pytest, скриптів запуску й кросплатформної збірки через PyInstaller.
- Створені/змінені файли: `.github/skills/build-and-test/SKILL.md`, `docs/ai-log.md`
- Помилки: Немає.
- Рішення: Зафіксовано точний виклик PyInstaller, перевірки результату збірки й тестів, використання окремих шляхів активації venv для POSIX і Windows та безпечний пропуск наявних файлів.

## 5. Створення skill github-actions
- Дата: 2026-12-04
- Запит: Створи skill .github/skills/github-actions/SKILL.md з YAML front matter (name: github-actions, description: ...).

Призначення: створення .github/workflows/ci.yml для складання й тестування на Windows, Linux і macOS.

Обов'язкові розділи: "Коли застосовувати", "Вхід" (з прикладом), "Вихід", "Перевірки", "Типова помилка та дії".

Вимоги до ci.yml, які skill має описати:
- тригери: push і pull_request для гілок develop та master; додатково workflow_dispatch;
- одна job з strategy.matrix.os: [ubuntu-latest, windows-latest, macos-latest], fail-fast: false;
- кроки: actions/checkout, actions/setup-python (версія 3.11+), запуск тільки скрипта збірки: на Linux і macOS "bash ci.sh" (shell: bash), на Windows "ci.bat" (shell: cmd), далі actions/upload-artifact з виконуваним файлом hello з build/dist/ (ім'я артефакту з matrix.os);
- у workflow не має бути логіки збірки й тестів: вона лише в ci.sh / ci.bat;
- жодних секретів у файлі.

Перевірки: YAML валідний; у matrix є всі три ОС; є кроки checkout, запуск скрипта й завантаження артефакту.

Типова помилка та дії: відсутня одна з ОС у matrix; неправильний shell на Windows; пропущений крок upload-artifact.
- Відповідь (коротко): Створено інструкцію skill для кросплатформного GitHub Actions workflow зі збіркою через ci.sh/ci.bat і завантаженням артефактів.
- Створені/змінені файли: `.github/skills/github-actions/SKILL.md`, `docs/ai-log.md`
- Помилки: Немає.
- Рішення: Уточнено умовні steps і shell для Windows та POSIX, версію Python, матрицю ОС, назву артефакту з matrix.os і перевірку відсутнього артефакту; збірку й тести залишено в CI-скриптах.
