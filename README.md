# Лабораторна робота №1 — AI-агент для розробки та CI/CD

**Студент:** Кусмина Артур Андрійович  
**Група:** КІ-406  
**Варіант:** 2 — Python, `venv` + скрипт запуску, `pytest`

Проєкт має містити кросплатформний застосунок Hello World і AI-агента `build-engineer`, який автоматизує створення структури проєкту, налаштування запуску й тестування та CI workflow.

## Як запустити агента

1. Відкрийте репозиторій у VS Code.
2. У Chat view виберіть harness **Local** і custom agent `build-engineer`.
3. Запустіть prompt `init`. Якщо slash-команда `/init` перехоплюється вбудованою командою VS Code, відкрийте **Chat: Run Prompt…** і виберіть `init` серед prompt files. Запасний варіант — відкрити `.github/prompts/init.prompt.md` і натиснути **Run Prompt**.

> **Сумісність VS Code:** prompt-файли `.prompt.md` наразі запускаються лише в harness **Local**, не в Copilot harness. VS Code позначає Local як застарілий із запланованим вилученням у лютому 2027 року; для Copilot harness повторювані сценарії потрібно буде перенести в skills.

## Як зібрати й запустити проєкт

Інструкція з командами для створення віртуального середовища, запуску застосунку й тестів: [docs/usage.md](docs/usage.md).

## Структура репозиторію

```text
.
├── .github/
│   ├── agents/build-engineer.agent.md       # manifest
│   ├── copilot-instructions.md              # постійні правила
│   ├── prompts/                              # commands та orchestrator
│   └── skills/                               # skills
├── docs/
│   ├── ai-log.md                             # журнал взаємодії з AI
│   ├── architecture.md                       # архітектура агента
│   └── usage.md                              # інструкція запуску
├── scripts/                                  # скрипти запуску та CI
├── src/                                      # код Hello World
├── tests/                                    # тести pytest
└── README.md
```

## Документація

- [Архітектура агента](docs/architecture.md)
- [Журнал взаємодії з AI](docs/ai-log.md)
- [Інструкція запуску проєкту](docs/usage.md)
