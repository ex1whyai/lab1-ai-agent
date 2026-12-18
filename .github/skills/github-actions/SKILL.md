---
name: github-actions
description: Create or safely update a minimal cross-platform GitHub Actions CI workflow that delegates all build and test logic to the existing repository scripts.
---

# GitHub Actions

## Призначення і коли застосовувати

Застосовуй цей skill після створення `scripts/ci.sh` і `scripts/ci.bat`, щоб налаштувати або перевірити GitHub Actions workflow для Windows, Linux і macOS. У workflow дозволені виклики готових скриптів, але не логіка збірки чи тестування.

## Вхідні дані (параметри)

- Наявні `scripts/ci.sh` і `scripts/ci.bat`; перевір їх існування до редагування workflow.
- Цільові гілки `develop` і `master`.
- Матриця ОС: `ubuntu-latest`, `windows-latest`, `macos-latest`.
- Наявний workflow і зміни користувача, які потрібно зберегти.

## Вихідні файли/результати

- `.github/workflows/ci.yml` з `push` і `pull_request` тригерами для `develop` та `master`.
- Мінімальні дозволи `permissions: contents: read`.
- Одна job із `strategy.matrix.os: [ubuntu-latest, windows-latest, macos-latest]`.
- Кроки checkout, setup Python за потреби, умовний виклик CI-скрипта за `runner.os`, завантаження executable як artifact.
- Workflow без секретів і без inline логіки збірки/тестування.

## Кроки

1. Перевір `scripts/ci.sh`, `scripts/ci.bat`, поточний workflow і Git-стан; якщо CI-скриптів немає, повідом про передумову й не створюй workflow, що посилається на неіснуючі файли.
2. Створи каталог `.github/workflows/`, якщо його ще немає. Якщо `ci.yml` існує, збережи несуміжні зміни й модифікуй лише необхідні секції.
3. Налаштуй `push` та `pull_request` лише для `develop` і `master`; обмеж permissions до `contents: read`.
4. Створи рівно одну job із матрицею всіх трьох ОС. Додай checkout і setup Python 3.11+ через відповідну action.
5. Для Windows викликай лише `scripts/ci.bat` у `cmd`; для Linux/macOS — лише `scripts/ci.sh` у `bash`, розділивши кроки за `if: runner.os`.
6. Після успішного CI завантаж `build/dist/` як artifact з унікальною назвою для кожної ОС та `if-no-files-found: error`.
7. Не додавай кроків із `pip install`, pytest, PyInstaller, компіляцією, smoke-тестом або іншою логікою проєкту до YAML: усе це належить CI-скриптам.
8. Поясни обрані major-версії actions і перевір workflow локально через YAML parser та вимоги матриці.

### Major-версії actions

Станом на 2026-12-07 використовуй:

- `actions/checkout@v7` — checkout репозиторію.
- `actions/setup-python@v7` — інсталяція Python 3.11+.
- `actions/upload-artifact@v7` — збереження зібраного каталогу як artifact.

Ці major-версії були звірені з офіційними сторінками релізів перед створенням інструкції. Перед фактичним оновленням workflow перевір сторінки релізів повторно, якщо версії могли змінитися. GitHub-hosted runners мають підтримувати runtime actions; self-hosted runner, якщо він використовується, має бути сумісний із Node.js 24 actions (мінімум runner 2.327.1).

Офіційні джерела:

- [actions/checkout releases](https://github.com/actions/checkout/releases)
- [actions/setup-python releases](https://github.com/actions/setup-python/releases)
- [actions/upload-artifact releases](https://github.com/actions/upload-artifact/releases)

## Перевірки

- YAML розбирається без помилки (наприклад, через `yaml.BaseLoader`, щоб ключ `on` залишився рядком у PyYAML).
- Є `push` і `pull_request` із гілками `develop`, `master`; `permissions.contents` має значення `read`.
- Є рівно одна job і матриця містить усі три runner labels.
- Є checkout, setup-python, conditional запуск `scripts/ci.bat` для Windows, conditional запуск `scripts/ci.sh` для Linux/macOS, а також upload-artifact для `build/dist/`.
- Усі `run:`-кроки викликають тільки потрібний CI-скрипт; YAML не містить логіки встановлення залежностей, pytest чи складання.
- У workflow немає секретів або credentials; не друкуй підозрілі значення під час перевірки.
- Перевірка не стверджує про успіх віддаленого GitHub Actions run, якщо він фактично не запускався.

## Приклад входу

```text
workflow: .github/workflows/ci.yml
branches: [develop, master]
matrix: [ubuntu-latest, windows-latest, macos-latest]
scripts:
  windows: scripts/ci.bat
  unix: scripts/ci.sh
```

## Очікуваний результат

Одна мінімальна CI job запускається для трьох ОС на push і pull request до `develop` або `master`. Job делегує перевірки готовим скриптам, а успішна збірка публікує executable artifact окремо для кожної ОС. У workflow немає секретів.

## Типовий сценарій помилки і що робити

Якщо скрипт для runner OS відсутній, не замінюй його inline командами й не додавай умовний успішний fallback: повідом про відсутню передумову, повернись до skill `build-and-test` і повтори створення workflow після появи скриптів. Якщо YAML parser вважає `on` булевим ключем, використовуй YAML `BaseLoader` або інший YAML 1.2-сумісний спосіб перевірки, а не змінюй коректну GitHub Actions syntax. Якщо artifact не знайдено, перевір контракт CI-скрипта й шлях `build/dist/`; збережи `if-no-files-found: error`.

## Ідемпотентність

Перед створенням workflow перевіряй, чи він існує. Повторний запуск зберігає сумісні користувацькі зміни, не додає дубльованих тригерів, job, кроків чи permissions і не змінює CI-скрипти. При невідповідностях оновлюй лише потрібні YAML-вузли та показуй diff.
