"""Той самий текст, різні моделі: скільки вхідних токенів порахує кожна.

Потрібен OPENROUTER_API_KEY, прогін коштує менше цента.
Запуск:  uv run models/tokens/02_count_via_api.py
З ключем у .env:  uv run --env-file .env models/tokens/02_count_via_api.py
"""

import os
import sys

from openai import OpenAI

MODELS = [
    "openai/gpt-4o-mini",
    "google/gemini-2.5-flash-lite",
    "mistralai/ministral-8b-2512",
]

TEXTS = {
    "англійська": "Our support team replies within one business day. If your order has not arrived, "
    "please send us the order number and we will check its status.",
    "українська": "Наша служба підтримки відповідає протягом одного робочого дня. Якщо ваше замовлення "
    "не надійшло, надішліть нам його номер, і ми перевіримо статус.",
}

if not os.environ.get("OPENROUTER_API_KEY"):
    sys.exit("Немає OPENROUTER_API_KEY. Як його додати, описано в README.md, розділ «API-ключ».")

client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=os.environ["OPENROUTER_API_KEY"])


def input_tokens(model: str, text: str) -> int:
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": text}],
        max_tokens=16,  # відповідь нам не потрібна, тільки лічильник
    )
    return response.usage.prompt_tokens


# Провайдер додає до тексту службові токени розмітки чату, тому числа трохи більші, ніж у tiktoken.
print(f"{'модель':<32}" + "".join(f"{lang:>12}" for lang in TEXTS))
for model in MODELS:
    print(f"{model:<32}" + "".join(f"{input_tokens(model, text):>12}" for text in TEXTS.values()))
