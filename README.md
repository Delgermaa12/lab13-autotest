# Лаб 13 — Автомат тест үүсгэлт: Pynguin, Hypothesis, LLM

**F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест (2026)**
Оюутан: О.Дэлгэрмаа (B232270024)

Нэг бай модуль (`calc.py`) дээр гурван автомат тест үүсгэх аргыг уралдуулж харьцуулав:
**(A)** хайлтад суурилсан — Pynguin, **(B)** шинж чанарт суурилсан — Hypothesis, **(C)** LLM — 2 AI туслах.
`calc.py`-ийн толгойн docstring = спецификаци (oracle). `calc.py`-г огт өөрчлөөгүй — нуугдсан алдааг аль арга олохыг л ажиглав.

## Орчин

| | |
|---|---|
| OS | Debian 13 (Linux 6.12), x86_64 |
| Python | 3.13.5 (venv) |
| pytest / pytest-cov | 8.4.2 / 7.1.0 |
| Hypothesis | 6.170.35 |
| Pynguin | 0.48.0 |
| mutmut | 3.10.0 |

```bash
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python3 -c "import calc; print(calc.letter_grade(95))"   # A
```

`pytest.ini` (`pythonpath = .`) нэмсэн: үүнгүйгээр `tests_pynguin/test_calc.py` доторх `import calc`
`ModuleNotFoundError: No module named 'calc'` гэж унаж байсан (тест нь дэд хавтсанд байгаа тул).

**Хамралтыг хэрхэн тоолсон:** `pytest --cov=calc --cov-branch`-ийн `term` тайлан line+branch-ийг нийлүүлж нэг % гаргадаг.
Тиймээс `--cov-report=json`-оос `covered_lines/num_statements` (Line %) ба `covered_branches/num_branches` (Branch %)-ийг тусад нь бодов.
`calc.py`: 39 мөр (statement), 30 салбар.

## Репозиторийн бүтэц

```
calc.py, requirements.txt, pytest.ini
tests_pynguin/       A — Pynguin-ий үүсгэсэн тестүүд
tests_hypothesis/    B — шинж чанарт суурилсан тестүүд
tests_ai1/           C — AI 1 (Claude Opus 5.5)
tests_ai2/           C — AI 2 (Google Gemini, вэб)
docs/ai_prompts/     C — AI-д өгсөн prompt-ууд ба түүхий хариунууд (+ нэмэлт: Claude Haiku-гийн туршилт)
```
