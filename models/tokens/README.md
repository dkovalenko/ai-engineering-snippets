# Токени

Приклади до сторінки курсу «Токени».

| Файл | Що робить | API-ключ |
| --- | --- | --- |
| [`tokens.ipynb`](tokens.ipynb) | Покроково: порахувати токени, побачити їхні межі, порівняти словники, порахувати вартість | Ні |
| [`01_count_tokens.py`](01_count_tokens.py) | Найкоротший приклад підрахунку з `tiktoken` | Ні |
| [`02_count_via_api.py`](02_count_via_api.py) | Той самий текст у трьох моделях різних компаній: лічильники не збігаються | Так, менше цента |

```bash
uv run models/tokens/01_count_tokens.py
uv run models/tokens/02_count_via_api.py
```

**Спробуйте змінити:** підставте в `01_count_tokens.py` свій текст, а в `02_count_via_api.py` іншу модель зі [списку OpenRouter](https://openrouter.ai/models).
