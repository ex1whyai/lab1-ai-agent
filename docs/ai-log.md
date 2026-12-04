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

## 6. Створення команди git-init
- Дата: 2026-12-04
- Запит: Створи prompt-файл .github/prompts/git-init.prompt.md. Front matter: description (коротко про команду) і agent: build-engineer.

Command git-init має мати розділи: "Передумови", "Дії", "Очікувані файли", "Перевірки", "Повідомлення про помилку".

Дії: перевірити, що поточний каталог є Git-репозиторієм (якщо ні, повідомити, що треба виконати git init, і зупинитися); створити .gitignore, якщо його нема, або додати лише відсутні рядки (.venv/, build/, dist/, __pycache__/, .pytest_cache/, *.spec, .env); показати git status і поточну гілку.
Заборонено: видаляти файли, виконувати commit чи push.
Команда має бути придатною до повторного запуску: не дублює рядки.
- Відповідь (коротко): Створено prompt-команду git-init з перевіркою репозиторію, безпечним оновленням .gitignore та показом статусу й поточної гілки.
- Створені/змінені файли: `.github/prompts/git-init.prompt.md`, `docs/ai-log.md`
- Помилки: Немає.
- Рішення: Додано чітке припинення роботи поза Git-репозиторієм, точні умови ідемпотентного додавання рядків і заборону будь-яких інших змін, commit чи push.

## 7. Створення команди create-project
- Дата: 2026-12-04
- Запит: Створи .github/prompts/create-project.prompt.md. Front matter: description і agent: build-engineer.

Розділи: "Передумови", "Дії", "Очікувані файли", "Перевірки", "Повідомлення про помилку".

Дії: виконати skill .github/skills/project-scaffold/SKILL.md з параметрами language=python, name=hello. Очікувані файли: src/hello.py, README.md, .gitignore, каталоги src/ tests/ docs/. Перевірка: python src/hello.py друкує "Hello, World!". Повторний запуск не перезаписує існуючі файли. При помилці зупинитись і показати причину.
- Відповідь (коротко): Створено prompt-команду create-project для запуску project-scaffold з параметрами python/hello та перевірки результату.
- Створені/змінені файли: `.github/prompts/create-project.prompt.md`, `docs/ai-log.md`
- Помилки: Немає.
- Рішення: Команда делегує створення skill-у, явно перелічує очікувані шляхи, зберігає правила незатирання файлів і зупиняється з причиною на помилці.

## 8. Створення команди create-build
- Дата: 2026-12-04
- Запит: Створи .github/prompts/create-build.prompt.md. Front matter: description і agent: build-engineer.

Розділи: "Передумови" (src/hello.py існує), "Дії", "Очікувані файли", "Перевірки", "Повідомлення про помилку".

Дії: виконати skill .github/skills/build-and-test/SKILL.md. Очікувані файли: requirements.txt, requirements-dev.txt, pytest.ini, tests/test_basic.py, ci.sh, ci.bat, run.sh, run.bat. Перевірка: виконати ci.sh (на Windows ci.bat) і переконатися, що створено build/dist/hello (hello.exe) і тест TestBasicAddition пройшов. Повторний запуск не дублює вміст файлів. При помилці зупинитись, показати вивід і не вважати крок успішним.
- Відповідь (коротко): Створено prompt-команду create-build для запуску skill build-and-test та локальної перевірки збірки й тестів.
- Створені/змінені файли: `.github/prompts/create-build.prompt.md`, `docs/ai-log.md`
- Помилки: Немає.
- Рішення: Додано передумову наявності src/hello.py, правила пропуску наявних файлів, вибір CI-скрипту за ОС і вимоги показувати вивід та зупинятися на першій помилці.

## 9. Створення команди create-actions
- Дата: 2026-12-04
- Запит: Створи .github/prompts/create-actions.prompt.md. Front matter: description і agent: build-engineer.

Розділи: "Передумови" (існують ci.sh та ci.bat), "Дії", "Очікувані файли", "Перевірки", "Повідомлення про помилку".

Дії: виконати skill .github/skills/github-actions/SKILL.md і створити .github/workflows/ci.yml. Перевірка: YAML валідний і матриця містить ubuntu-latest, windows-latest, macos-latest. Якщо ci.yml уже існує, оновити, а не дублювати. При помилці зупинитись і показати причину.
- Відповідь (коротко): Створено prompt-команду create-actions для створення або оновлення CI workflow з перевіркою YAML і матриці ОС.
- Створені/змінені файли: `.github/prompts/create-actions.prompt.md`, `docs/ai-log.md`
- Помилки: Немає.
- Рішення: Команда делегує skill-у github-actions, вимагає наявність обох CI-скриптів, зберігає наявний workflow без дублювання та зупиняється з поясненням на помилці.

## 10. Створення скрипту перевірки проєкту
- Дата: 2026-12-04
- Запит: Створи Python-скрипт scripts/check.py (лише стандартна бібліотека, крім yaml з PyYAML), який ТІЛЬКИ ПЕРЕВІРЯЄ проєкт і нічого не змінює у відстежуваних файлах.

Перевірки (кожна виводить PASS або FAIL з поясненням):
1. Існує .github/agents/build-engineer.agent.md і містить слова про роль, заборонені дії та критерії завершення.
2. Існують три SKILL.md у .github/skills/ (project-scaffold, build-and-test, github-actions) і кожен має розділи: "Коли застосовувати", "Вхід", "Вихід", "Перевірки", "Типова помилка".
3. Існують усі шість prompt-файлів у .github/prompts/ (git-init, create-project, create-build, create-actions, check, init).
4. init.prompt.md згадує git-init, create-project, create-build, create-actions, check саме в такому порядку.
5. Існують src/hello.py, tests/test_basic.py, ci.sh, ci.bat, pytest.ini.
6. .github/workflows/ci.yml читається як YAML і містить ubuntu-latest, windows-latest, macos-latest та запуск ci.sh / ci.bat.
7. Виконується збірка й тести: на Linux/macOS "bash ci.sh", на Windows "ci.bat"; код завершення 0, існує build/dist/hello (hello.exe).
8. У git ls-files немає шляхів, що починаються з build/, .venv/, dist/, і немає файлів .env.
9. .gitignore містить build/ і .venv/.
10. У відстежуваних файлах немає схожих на секрети рядків (ghp_, github_pat_, "password=", "token=" з реальним значенням).

Скрипт повертає код 0, якщо все PASS, і 1, якщо є хоча б один FAIL. Наприкінці друкує підсумок. Додай докстрінг із поясненням використання.
- Відповідь (коротко): Створено стандартнобібліотечний скрипт check.py для десяти перевірок, запуску локального CI та підсумкового коду завершення.
- Створені/змінені файли: `scripts/check.py`, `docs/ai-log.md`
- Помилки: Немає.
- Рішення: Реалізовано окремий PASS/FAIL для кожної перевірки, YAML-читання через PyYAML, виявлення секретоподібних значень без виведення самих значень і порівняння відстежуваних файлів до/після запуску CI.

## 11. Створення команди check
- Дата: 2026-12-04
- Запит: Створи .github/prompts/check.prompt.md. Front matter: description і agent: build-engineer.

Розділи: "Передумови", "Дії", "Очікувані файли", "Перевірки", "Повідомлення про помилку".

Command check НЕ ЗМІНЮЄ проєкт. Дії: виконати "python scripts/check.py" (python3 на Linux/macOS), показати повний вивід, пояснити кожен FAIL і зупинитися без автоматичного виправлення. Команда не створює й не змінює відстежувані файли.
- Відповідь (коротко): Створено prompt-команду check для запуску скрипту перевірки, показу повного виводу та пояснення FAIL без виправлень.
- Створені/змінені файли: `.github/prompts/check.prompt.md`, `docs/ai-log.md`
- Помилки: Немає.
- Рішення: Зафіксовано команду для Windows і POSIX, заборону змін і автоматичних виправлень та очікування, що скрипт не змінює відстежувані файли.

## 12. Створення оркестратора init
- Дата: 2026-12-04
- Запит: Створи .github/prompts/init.prompt.md. Front matter: description і agent: build-engineer.

Розділи: "Передумови", "Дії", "Очікувані файли", "Перевірки", "Повідомлення про помилку", "Обробка помилок".

Command init є оркестратором. Він послідовно виконує інструкції з файлів:
1. .github/prompts/git-init.prompt.md
2. .github/prompts/create-project.prompt.md
3. .github/prompts/create-build.prompt.md
4. .github/prompts/create-actions.prompt.md
5. .github/prompts/check.prompt.md

Правила: перед початком перевірити передумови; після кожного кроку перевірити його результат; на першій помилці зупинитися й показати звіт (який крок, що не так, що робити); не вважати роботу успішною без проходження check; наприкінці вивести підсумковий звіт зі списком створених файлів. Повторний запуск не руйнує проєкт і не дублює конфігурації.
- Відповідь (коротко): Створено prompt-команду init як послідовний оркестратор п'яти команд із перевірками, зупинкою на помилці та фінальним звітом.
- Створені/змінені файли: `.github/prompts/init.prompt.md`, `docs/ai-log.md`
- Помилки: Немає.
- Рішення: Перед виконанням усіх кроків додано preflight-перевірку, після кожного кроку — валідацію результату; успіх дозволений лише після PASS усіх перевірок у check.

## 13. Заповнення архітектури та README
- Дата: 2026-12-04
- Запит: Заповни docs/architecture.md: які проблеми вирішує агент build-engineer, які skills і commands є, які дані передаються між етапами (мова та назва проєкту → структура → скрипти збірки → workflow → звіт check), як оркестратор init обробляє помилки. Додай таблицю відповідності файлів рекомендованій структурі лабораторної (замість CMakeLists.txt: requirements-dev.txt, pytest.ini, ci.sh, ci.bat) і схему взаємодії manifest → skills → commands → orchestrator.
Заповни README.md: ПІБ Кусмина Артур Андрійович, група КІ-406, варіант 2 (Python, venv + скрипт запуску, pytest), короткий опис проєкту та інструкція запуску агента.
- Відповідь (коротко): Додано опис архітектури, відповідність структури лабораторної та інструкції запуску агента й Python-проєкту в README.
- Створені/змінені файли: `docs/architecture.md`, `README.md`, `docs/ai-log.md`
- Помилки: Немає.
- Рішення: README доповнено зі збереженням наявного заголовка та UTF-16LE кодування; architecture описує наявні skills/commands, потік файлів між етапами, заміну CMakeLists.txt і зупинку init на першій помилці.

## 14. Повторна перевірка scripts/check.py
- Дата: 2026-12-04
- Запит: Створи Python-скрипт scripts/check.py (лише стандартна бібліотека, крім yaml з PyYAML), який ТІЛЬКИ ПЕРЕВІРЯЄ проєкт і нічого не змінює у відстежуваних файлах.

Перевірки (кожна виводить PASS або FAIL з поясненням):
1. Існує .github/agents/build-engineer.agent.md і містить слова про роль, заборонені дії та критерії завершення.
2. Існують три SKILL.md у .github/skills/ (project-scaffold, build-and-test, github-actions) і кожен має розділи: "Коли застосовувати", "Вхід", "Вихід", "Перевірки", "Типова помилка".
3. Існують усі шість prompt-файлів у .github/prompts/ (git-init, create-project, create-build, create-actions, check, init).
4. init.prompt.md згадує git-init, create-project, create-build, create-actions, check саме в такому порядку.
5. Існують src/hello.py, tests/test_basic.py, ci.sh, ci.bat, pytest.ini.
6. .github/workflows/ci.yml читається як YAML і містить ubuntu-latest, windows-latest, macos-latest та запуск ci.sh / ci.bat.
7. Виконується збірка й тести: на Linux/macOS "bash ci.sh", на Windows "ci.bat"; код завершення 0, існує build/dist/hello (hello.exe).
8. У git ls-files немає шляхів, що починаються з build/, .venv/, dist/, і немає файлів .env.
9. .gitignore містить build/ і .venv/.
10. У відстежуваних файлах немає схожих на секрети рядків (ghp_, github_pat_, "password=", "token=" з реальним значенням).

Скрипт повертає код 0, якщо все PASS, і 1, якщо є хоча б один FAIL. Наприкінці друкує підсумок. Додай докстрінг із поясненням використання.
- Відповідь (коротко): Наявний scripts/check.py перевірено; нової версії не створював, щоб не перезаписувати робочий файл.
- Створені/змінені файли: `docs/ai-log.md`
- Помилки: Запуск check.py повернув 1 через відсутні файли проєкту (src/hello.py, tests/test_basic.py, ci.sh, ci.bat, pytest.ini), workflow ci.yml і .gitignore.
- Рішення: Збережено наявний скрипт; він вивів 6 PASS і 4 FAIL, що відповідає незавершеній структурі проєкту, і не змінював відстежуваних файлів.

## 15. Аудит і виправлення файлів агента
- Дата: 2026-12-04
- Запит:

```text
Проведи аудит і виправ помилки в файлах агента цього репозиторію. Git не чіпай: жодних commit, push, checkout чи reset. Проєкт Hello World (src/, tests/, ci.sh, ci.bat, ci.yml) НЕ створюй, це зробить команда init пізніше.

КРОК 1. Прочитай і перевір (нічого не змінюючи), потім виведи короткий список знайденого:
1. .github/agents/build-engineer.agent.md:
   - початок файлу: перший рядок "---", поля name: build-engineer і description, закриваючий "---"; немає code fence перед front matter; значення з двокрапкою або спецсимволами взяті в лапки (YAML має бути валідним);
   - є розділи: роль, область відповідальності, правила роботи з файлами, заборонені дії, доступні skills, доступні commands, порядок роботи, критерії успішного завершення;
   - у критеріях: ci.sh / ci.bat збирають виконуваний файл hello у build/dist/, тест TestBasicAddition проходить, ci.yml містить ubuntu-latest, windows-latest, macos-latest, build/ і .venv/ не під Git, check завершується без помилок.
2. Три SKILL.md у .github/skills/ (project-scaffold, build-and-test, github-actions): валідний YAML front matter (name, description) і розділи "Коли застосовувати", "Вхід" (з прикладом), "Вихід", "Перевірки", "Типова помилка та дії".
3. Шість файлів у .github/prompts/ (git-init, create-project, create-build, create-actions, check, init): front matter з description; розділи "Передумови", "Дії", "Очікувані файли", "Перевірки", "Повідомлення про помилку"; init посилається на git-init → create-project → create-build → create-actions → check саме в такому порядку, зупиняється на першій помилці й не вважає роботу успішною без check; check нічого не змінює.
4. scripts/check.py: нічого не змінює у відстежуваних файлах, покриває перевірки з його специфікації, повертає код 0 при повному PASS і 1 при FAIL. Чотири FAIL зараз (відсутні src/, tests/, ci.sh, ci.bat, ci.yml) є очікуваними, бо проєкт ще не згенеровано, їх не виправляй.
5. docs/architecture.md і README.md: є ПІБ Кусмина Артур Андрійович, група КІ-406, варіант 2 (Python, venv + скрипт запуску, pytest), інструкція запуску агента; в architecture.md є skills, commands, дані між етапами, обробка помилок оркестратором і таблиця відповідності файлів рекомендованій структурі (замість CMakeLists.txt: requirements-dev.txt, pytest.ini, ci.sh, ci.bat).

КРОК 2. Виправ усе знайдене, зберігаючи наявний зміст і не перезаписуючи те, що вже правильне. Додатково зроби обов'язково:
- Створи в корені .gitignore (якщо його нема) або допиши відсутні рядки: .venv/, build/, dist/, __pycache__/, .pytest_cache/, *.spec, .env. Не дублюй рядки.
- У skill build-and-test додай правило вибору інтерпретатора: на Windows спочатку "py -3.12", якщо недоступний, то "python"; на Linux і macOS спочатку python3.12, потім python3. Додай у "Типова помилка та дії": найновіші версії Python можуть бути несумісні з PyInstaller, тоді використовувати Python 3.12.
- У skill github-actions вкажи python-version "3.12" для actions/setup-python.
- Якщо на цих кроках щось у prompt-файлах чи skills суперечить одне одному, узгодь тексти.

КРОК 3. Не видаляй файли. Видалення scripts/__pycache__ не потрібне, достатньо .gitignore.

КРОК 4. Запусти "python scripts/check.py" (або py scripts/check.py) і покажи результат. Очікується, що залишаться FAIL лише через відсутній проєкт (src/, tests/, ci.sh, ci.bat, ci.yml).

КРОК 5. Допиши в docs/ai-log.md новий запис за шаблоном журналу: мій запит, перелік знайдених помилок, що виправлено, що не змінювалось і чому, результат check.py.

В кінці виведи підсумок: що знайдено, що виправлено, що залишилось і чому.
```
- Відповідь (коротко): Перевірено файли агента, skills, prompts, checker і документацію; додано .gitignore та узгоджено вимоги до Python 3.12 у build-and-test і GitHub Actions.
- Створені/змінені файли: `.gitignore`, `.github/skills/build-and-test/SKILL.md`, `.github/skills/github-actions/SKILL.md`, `.github/prompts/create-actions.prompt.md`, `docs/ai-log.md`
- Помилки: Перший запуск `python scripts/check.py` із батьківського каталогу повернув код 2, бо скрипт розташований у репозиторії. Повторний запуск із кореня репозиторію повернув код 1: PASS=7, FAIL=3 через відсутні `src/hello.py`, `tests/test_basic.py`, `ci.sh`, `ci.bat`, `pytest.ini`, `.github/workflows/ci.yml` та неможливість запустити відсутній `ci.bat`. Кількість звітів FAIL дорівнює трьом, оскільки перевірка групує частину відсутніх файлів; усі вони пов'язані лише з незгенерованим проєктом.
- Рішення: Аудит виявив відсутній кореневий `.gitignore`, неописаний порядок вибору Python і відсутню примітку про сумісність PyInstaller у build-and-test, а також неточність між вимогою Python 3.11+ у github-actions і потрібною версією 3.12. Створено `.gitignore` з усіма сімома рядками; додано вибір інтерпретатора та примітку про Python 3.12; вимогу 3.12 узгоджено у github-actions і create-actions. Маніфест агента, інші наявні розділи skills/prompts, README, architecture.md і scripts/check.py залишено без змін, бо вони відповідають вимогам. Проєктні файли та workflow не створювалися на прохання користувача. YAML front matter перевірено PyYAML; фактичний результат check.py показаний вище.
