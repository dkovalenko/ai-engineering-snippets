"""Рахує токени в тексті. API-ключ не потрібен.

Запуск:  uv run models/tokens/01_count_tokens.py
"""

import tiktoken

enc = tiktoken.get_encoding("o200k_base")

for text in ["My favorite sport is ping-pong", "Мій улюблений спорт — пінг-понг"]:
    print(len(enc.encode(text)), text)
