---
description: Створити початковий Python Hello World-проєкт за skill project-scaffold.
agent: build-engineer
---

# create-project

## Передумови

- Команду запущено з кореня Git-репозиторію.
- Існує `.github/skills/project-scaffold/SKILL.md`.
- Вхідні параметри: `language: Python` і назва проєкту.

## Дії

1. Переглянь наявні файли та робочі зміни.
2. Прочитай і виконай інструкції `.github/skills/project-scaffold/SKILL.md` із переданими параметрами.
3. Збережи наявні файли; створи відсутні або внеси лише потрібні мінімальні зміни.
4. Покажи перелік змін і результат запуску.

## Очікувані файли

- `src/hello/__init__.py`
- `src/hello/main.py`
- `src/hello/__main__.py`
- Каталоги `tests/` і `docs/`
- `README.md`, якщо його ще не було
- `.gitignore` з потрібними правилами, якщо їх бракує

## Команди перевірки

- Windows PowerShell: `$env:PYTHONPATH = 'src'; python -m hello`
- Linux/macOS: `PYTHONPATH=src python -m hello`
- Очікується stdout `Hello, World!` і exit code `0`.

## Повідомлення про помилку

Якщо skill відсутній, параметр мови не `Python`, наявний файл має конфліктний вміст або команда запуску не проходить — повідом конкретну причину й зупинись. Не видавай пропущений крок за успішний.

## Повторний запуск

Перед створенням кожного файла перевір його наявність. Дотримуйся ідемпотентності з skill: не перезаписуй наявний README чи код і не дублюй `.gitignore`-правила.
