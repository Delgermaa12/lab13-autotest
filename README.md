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

---

## Хэсэг A: Pynguin — хайлтад суурилсан үүсгэлт

```bash
export PYNGUIN_DANGER_AWARE=1
pynguin --project-path . --module-name calc --output-path tests_pynguin --maximum-search-time 120
pytest tests_pynguin -q                                  # 26 passed
pytest tests_pynguin --cov=calc --cov-report=term --cov-branch
```

**Үр дүн:** 120 секундын хайлтаар 26 тест үүссэн (23 `assert`, 18 `pytest.raises`). Бүгд ногоон.

| | Line % | Branch % | Хамрагдаагүй |
|---|---|---|---|
| Pynguin | **97.4%** (38/39) | **96.7%** (29/30) | `calc.py:53` — `scholarship`-ийн `return 70` |

Pynguin `gpa ∈ [3.4, 3.8)` ба `credits ≥ 12` гэсэн нарийн нөхцлийг хайлтаараа олж чадаагүй.
(Хайлт санамсаргүй тул дахин ажиллуулахад өөр тестүүд гарна.)

### Үүссэн тестүүдийн ажиглалт

```python
def test_0():
    var_39 = calc_.gpa(scores=b"W")
    assert var_39 == pytest.approx(3.0, abs=0.01, rel=0.01)
```
`bytes`-ийг жагсаалт мэт дамжуулсан: `b"W"` давтахад `87` бүхэл тоо гарах тул `letter_grade(87) = "B"` → 3.0.
Assertion нь "голч зөв үү" гэдгийг биш, **одоо юу буцааж байгааг** тэмдэглэсэн (regression oracle). Хүн ингэж бичихгүй — спецэд "дүнгүүдийн жагсаалт" гэсэн.

```python
def test_5():
    var_39 = True
    var_89 = calc_.total_score(att=var_39, lab=var_39, quiz1=var_39, quiz2=var_39, exam=var_39)
    assert var_89 == 5
```
`bool` нь `int`-ийн дэд төрөл учир `True+True+...=5`. Тест "ажиглагдсан утга 5" гэж л баталж байна; зааг утга (0, 10, 40, 30) огт шалгаагүй.

```python
def test_6():
    with pytest.raises(ValueError):
        calc_.total_score(att=-970.9, lab={}, quiz1=[1, -1306.16, "A"], quiz2={10},
                          exam={-1610.87, "Шалгалт 0-30 хоорондDBЛаб 0-40 хооронд", -1648})
```
Санамсаргүй төрлүүд (dict, list, set) — эхний `att < 0` шалгалтад л унадаг тул бусад аргумент юу ч байсан хамаагүй.
`ValueError`-ийн мессежийг шалгаагүй тул аль шалгалт ажилласан нь тодорхойгүй.

**Хүний бичсэн тестээс ялгаа:** нэр нь `test_0..test_25`, хувьсагч нь `var_39` — зорилго, нэр томьёо байхгүй;
специйн зааг утгуудыг бус хайлтаар олдсон утгуудыг ашиглана; хэд хэдэн тест бараг давхардсан (`test_0` ↔ `test_1`, `test_5` ↔ `test_8`);
утга нь хүний уншихад утгагүй ч салбар хамрахад үр дүнтэй.

### Асуулт: Pynguin нуугдсан алдааг олсон уу?

**Үгүй.** Pynguin-ий assertion-ууд кодын **одоогийн** зан төлөвийг "зөв" гэж хадгалдаг тул спецээс зөрсөн гаралтыг "буруу" гэж хэлэх чадваргүй —
`total_score(0, 45, 0, 0, 0)`-г дуудсан бол `assert ... == 45` гэж бичих байсан. Нэмж хэлэхэд `lab > 50` салбар өөрөө хамрагдсан
(`lab=2438` → `ValueError`) тул хамралт "lab-ийн шалгалт тестлэгдсэн" мэт харагдана, гэвч 41–50 завсрын утга нэг ч тестэд ороогүй.
