# AI Engineering: навчальні сніпети

Код зі сторінок курсу, який можна одразу запустити. Домашніх завдань тут немає.

[![Відкрити в GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/dkovalenko/ai-engineering-snippets?quickstart=1)

## Швидкий старт

1. Натисніть кнопку вище і створіть codespace. Потрібен акаунт GitHub.
2. Зачекайте кілька хвилин, доки встановляться залежності. Це буває лише першого разу.
3. Виконайте в терміналі:

   ```bash
   uv run models/tokens/01_count_tokens.py
   ```

Години Codespaces списуються з вашого безкоштовного місячного ліміту. Коли закінчите, зупиніть codespace на [github.com/codespaces](https://github.com/codespaces).

## Приклади

| Тема | Папка |
| --- | --- |
| Токени | [`models/tokens`](models/tokens) |

## Віджети

Інтерактивні сторінки, вбудовані в матеріали курсу. Працюють у браузері, запускати нічого не треба.

| Тема | Віджет |
| --- | --- |
| Токени | [Зберіть словник токенів](https://dkovalenko.github.io/ai-engineering-snippets/widgets/bpe.html) |

## API-ключ

Чи потрібен прикладу ключ, вказано в README теми. Ключ створюється на [openrouter.ai/keys](https://openrouter.ai/keys). Одразу поставте на нього ліміт витрат.

- **У Codespaces:** додайте секрет `OPENROUTER_API_KEY` у [налаштуваннях GitHub](https://github.com/settings/codespaces) і дайте йому доступ до цієї репи. Якщо codespace уже запущений, перезапустіть його.
- **На своєму комп'ютері:** скопіюйте `.env.example` у `.env`, впишіть ключ і запускайте так: `uv run --env-file .env <файл>`.

Не вписуйте ключ у код і не комітьте його. Файл `.env` уже додано в `.gitignore`.

## Запуск на своєму комп'ютері

Потрібен [uv](https://docs.astral.sh/uv/getting-started/installation/). Python і залежності він встановить сам.

```bash
git clone https://github.com/dkovalenko/ai-engineering-snippets.git
cd ai-engineering-snippets
uv run models/tokens/01_count_tokens.py
```
