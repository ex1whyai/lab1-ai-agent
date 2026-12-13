---
description: Створити кросплатформний GitHub Actions workflow за skill github-actions.
agent: build-engineer
---

# create-actions

## Передумови

- Команду запущено з кореня Git-репозиторію.
- Існує `.github/skills/github-actions/SKILL.md`.
- Існують `scripts/ci.sh` і `scripts/ci.bat`.

## Дії

1. Переглянь поточний workflow, CI-скрипти й робочі зміни.
2. Прочитай і виконай `.github/skills/github-actions/SKILL.md`.
3. Створи або мінімально доповни workflow із push і pull request тригерами для `develop` і `master`, permission `contents: read`, однією matrix job для Ubuntu, Windows і macOS, умовними викликами CI-скриптів та завантаженням artifact.
4. У YAML залиш тільки виклики наявних скриптів; не додавай inline логіку складання чи тестування і не додавай секретів.
5. Поясни обрані major-версії actions і покажи зміни.

## Очікувані файли

- `.github/workflows/ci.yml` — одна job із трьома ОС, checkout/setup-python, запуском `scripts/ci.sh` або `scripts/ci.bat` та upload artifact із `build/dist/`.

## Команди перевірки

- `python scripts/check.py` — якщо скрипт доступний.
- Інакше розбери YAML через PyYAML `BaseLoader` і перевір вручну тригери, permissions, одну job, matrix, кроки скриптів і artifact.
- Перевір `git diff -- .github/workflows/ci.yml`.

## Повідомлення про помилку

Якщо skill або CI-скрипти відсутні, YAML невалідний чи одна з ОС/умов/дій відсутня — назви конкретну проблему й не повідомляй про успіх. Не підміняй відсутні скрипти inline командами.

## Повторний запуск

Перевір наявний `ci.yml` і збережи несуміжні зміни. Не дублюй triggers, jobs чи steps; міняй лише необхідні YAML-вузли та не змінюй CI-скрипти цією командою.
