---
description: Налаштувати Python venv, pytest, скрипти запуску й CI-збірки за skill build-and-test.
agent: build-engineer
---

# create-build

## Передумови

- Команду запущено з кореня Git-репозиторію.
- Існує `.github/skills/build-and-test/SKILL.md`.
- Початковий пакет `src/hello` створено або його наявний стан перевірено.

## Дії

1. Переглянь існуючі вихідні файли й зміни.
2. Прочитай і виконай `.github/skills/build-and-test/SKILL.md`.
3. Створи або мінімально доповни функцію додавання, pytest-тест і конфігурацію.
4. Створи скрипти запуску, CI й `scripts/check.py` згідно зі skill; будь-який невдалий крок скрипта має повертати ненульовий код.
5. Запусти доступні перевірки й повідом фактичні результати.

## Очікувані файли

- `src/hello/calc.py`
- `tests/test_basic.py`
- `requirements.txt`, `requirements-dev.txt`, `pytest.ini`
- `scripts/run.sh`, `scripts/run.bat`
- `scripts/ci.sh`, `scripts/ci.bat`
- `scripts/check.py`

## Команди перевірки

- `python -m pytest -k BasicAddition`
- Запуск відповідного `scripts/ci.sh` або `scripts/ci.bat` на поточній ОС — перевірити тести, PyInstaller і smoke-запуск.
- `python scripts/check.py` — якщо скрипт створений і його залежності встановлені.

## Повідомлення про помилку

Якщо skill відсутній, prerequisite-файли конфліктують або тест/build/smoke-check не проходить — зупинись, назви команду та фактичну причину. Не маскуй помилку й не стверджуй, що CI скрипт перевірений на ОС, де його не запускали.

## Повторний запуск

Перевіряй кожен цільовий файл перед зміною, зберігай несуміжний вміст і застосовуй правила ідемпотентності skill. Використовуй `.venv/` і `build/` для ізольованих залежностей та артефактів; не видаляй файли.
