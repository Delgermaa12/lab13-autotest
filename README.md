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

---

## Хэсэг B: Hypothesis — шинж чанарт суурилсан тест

Файл: [`tests_hypothesis/test_properties.py`](tests_hypothesis/test_properties.py) — **14 шинж чанар, 6 өөр төрөл**.

| # | Тест | Функц | Төрөл |
|---|---|---|---|
| 1 | `test_letter_grade_in_valid_set` | letter_grade | гаралтын олонлог |
| 2 | `test_letter_grade_monotonic` | letter_grade | монотон |
| 3 | `test_letter_grade_out_of_range_raises` | letter_grade | алдааны гэрээ |
| 4 | `test_gpa_in_range` | gpa | муж / инвариант (0..4) |
| 5 | `test_gpa_metamorphic_permutation_and_duplication` | gpa | метаморф (холих, давхарлах → голч өөрчлөгдөхгүй) |
| 6 | `test_gpa_empty_raises` | gpa | алдааны гэрээ |
| 7 | `test_scholarship_in_valid_set` | scholarship | гаралтын олонлог {0, 50, 70, 100} |
| 8 | `test_scholarship_monotonic` | scholarship | монотон (gpa, credits өсөхөд буурахгүй) |
| 9 | `test_scholarship_violation_always_zero` | scholarship | инвариант |
| 10 | `test_scholarship_invalid_raises` | scholarship | алдааны гэрээ |
| 11 | `test_total_score_range_or_value_error` | total_score | муж + алдааны гэрээ, **бүх 5 талбар -5..60** |
| 12 | `test_total_score_is_sum_inside_spec` | total_score | test oracle (спец = нийлбэр) |
| 13 | `test_total_score_metamorphic_plus_one` | total_score | метаморф (+1 → нийлбэр +1) |
| 14 | `test_total_score_single_field_out_of_spec_raises` | total_score | алдааны гэрээ, **нэг талбар -5..60**, `max_examples=1000` |

`total_score`-ийн оролтыг спецээс өргөн (**-5..60**) мужаас үүсгэж, специйн гадуур бол `ValueError`, дотор бол `0..100` гэж шалгав.

### Олдсон алдаа — Hypothesis-ийн shrink хийсэн сөрөг жишээ

```
$ pytest tests_hypothesis -q
FAILED tests_hypothesis/test_properties.py::test_total_score_single_field_out_of_spec_raises
E           Failing test case: test_total_score_single_field_out_of_spec_raises(
E               att=0,
E               lab=0,
E               quiz1=0,
E               quiz2=0,
E               exam=0,
E               key='lab',
E               wild=41,
E           )
E       Failed: DID NOT RAISE <class 'ValueError'>
1 failed, 13 passed
```

Жигд стратеги (#11) ч олсон үедээ яг ижил жишээ рүү shrink хийсэн (`--hypothesis-seed=7`):

```
E           Failing test case: test_total_score_range_or_value_error(
E               att=0, lab=41, quiz1=0, quiz2=0, exam=0,
E           )
```

**Тайлбар:** спецэд лаб **0–40**, харин код `if lab < 0 or lab > 50:` гэж шалгадаг (мессеж нь "Лаб 0-40" гэсэн хэвээр — хуулахдаа гарсан алдаа).
Тиймээс `lab = 41..50` хүлээн авагдана. Hypothesis бусад талбарыг 0 болгож, lab-ийг заагаас **яг 1 илүү** утга (41) хүртэл багасгасан —
энэ нь алдааны хамгийн цэвэр илэрхийлэл. Үр дагавар нь "буцаах утга ҮРГЭЛЖ 0–100" гэрээ ч эвдэрнэ: `total_score(10, 50, 10, 10, 30) = 110`.

Тест улаан хэвээр үлдсэн — алдаа нь `calc.py`-д (бай модуль), тестэд биш.

### Чухал ажиглалт: өргөн муж хангалтгүй, тархалт чухал

Эхлээд зөвхөн #11-ийг (5 талбарыг бүгдийг -5..60-аас) бичихэд анхны ажиллуулалт **ногоон** гарсан — алдаа олдоогүй!
Алдаа гарахын тулд бусад 4 талбар бүгд хүчинтэй бас lab 41..50 байх ёстой — ийм оролт ховор.
`.hypothesis` санг цэвэрлэж 20 өөр seed-ээр хэмжив:

| Шинж чанар | Алдааг олсон seed |
|---|---|
| #11 бүх талбар -5..60 (100 жишээ) | **3 / 20** |
| #14 нэг талбар -5..60, бусад хүчинтэй (100 жишээ) | 9 / 20 |
| #14 + `max_examples=1000` | **20 / 20** |

Тиймээс #14-ийг нэмсэн. Нэг удаа олдсон алдааг Hypothesis `.hypothesis/` санд хадгалж дараагийн ажиллуулалтад эхэлж давтдаг,
гэвч тэр хавтас `.gitignore`-д байгаа тул шинэ clone дээр найдвартай олдохын тулд хайлтын төсвийг нэмэх шаардлагатай байв.

### Хамралт

```
pytest tests_hypothesis --cov=calc --cov-branch
calc.py      39      0     30      0   100%
```

| | Line % | Branch % |
|---|---|---|
| Hypothesis | **100%** (39/39) | **100%** (30/30) |

---

## Хэсэг C: LLM — хоёр AI-гийн уралдаан

| | AI 1 | AI 2 |
|---|---|---|
| Туслах | **Claude Opus 5.5** (Anthropic, Claude Code CLI: `claude -p --model opus`) | **Google Gemini** (gemini.google.com, вэб чат) |
| Хавтас | [`tests_ai1/`](tests_ai1/) | [`tests_ai2/`](tests_ai2/) |

Хоёуланд нь **ижил prompt** өгсөн ([`docs/ai_prompts/01_prompt_ai1_ai2.txt`](docs/ai_prompts/01_prompt_ai1_ai2.txt)) —
лабын жишээ prompt + `calc.py` бүтнээрээ (docstring-спецтэй нь).
Түүхий хариунууд: [`ai1_response.md`](docs/ai_prompts/ai1_response.md), [`ai2_response.py`](docs/ai_prompts/ai2_response.py).
Хариунаас Python кодыг л хуулж тест файл болгосон.

> Эхлээд AI 2-оор Antigravity (Gemini) CLI-г ашиглахаар оролдсон боловч миний аккаунтад "No models available" гарсан тул
> Gemini-г вэбээр ашигласан. Хооронд нь Claude Haiku 5.5-аар ч туршсан — үр дүнг нь доор **нэмэлт ажиглалт** болгон үлдээв.

### Анхны ажиллуулалт (засварлахаас өмнө)

| | Тест | Уналт | Line % | Branch % |
|---|---|---|---|---|
| AI 1 — Claude Opus | 180 | 7 failed | 100% | 100% |
| AI 2 — Gemini | 59 | 1 failed | 100% | 100% |

### Засварын бүртгэл (hallucination-ы жишээнүүд)

Зарчим: тест **спецтэй** зөрж байвал — тест буруу (hallucination) → засна/хасна.
Тест спецтэй таарч, **код** буруу байвал — тест зөв, нуугдсан алдааг барьж байна → `xfail(strict=True)` болгож багцыг ногоон болгосон
(`calc.py` засагдвал XPASS болж strict учир дахин улаан гарна — алдааны "дохиолол" хэвээр үлдэнэ).

| # | AI | Тест | Юу болсон | Шийдвэр |
|---|---|---|---|---|
| 1 | AI 1 | `test_above_upper_bound_raises[lab-40.01 / lab-41 / lab-50]` | `ValueError` хүлээсэн, код зөвшөөрсөн — **зөв тест**, нуугдсан алдаа | `xfail(strict=True)` |
| 2 | AI 1 | `test_accepted_input_never_exceeds_100` (lab=45, 50) | "зөвшөөрсөн оролт ≤ 100" — 3 хослол 105, 110 буцаасан. **Зөв тест** | lab=45/50 параметрт `xfail(strict=False)` (нийлбэр ≤100 хослолууд XPASS болдог) |
| 3 | AI 1 | `test_max_accepted_total_is_100` | `total_score(10, 50, 10, 10, 30)` → 110 — **зөв тест** | `xfail(strict=True)` |
| 4 | AI 1 | `test_exact_upper_bound_accepted` | Ногоон байсан ч **хоосон**: `field`-ээр parametrize хийсэн атлаа `field`-ийг ашиглаагүй — 6 ижил тест (hallucination: "parametrize хийсэн мэт") | Засав: зөвхөн `field`-ийг дээд заагт тавьж үр дүнг шалгадаг болгов |
| 5 | AI 2 | `test_total_score_out_of_range[5-41-5-5-15]` | `DID NOT RAISE ValueError` — **зөв тест**, нуугдсан алдаа | `xfail(strict=True)` |

Засварын дараа: **AI 1** — 152 passed, 7 xfailed, 21 xpassed; **AI 2** — 58 passed, 1 xfailed. Хоёулаа ногоон.

Gemini-ийн анхны багцад спецтэй зөрсөн (hallucination) тест гараагүй — scholarship-ийн бүх зааг (3.79/15 → 70, 3.4/11 → 50, 3.39/12 → 50)
зөв байсан. Харин Gemini-ийн багц AI 1-ээс 3 дахин цөөн тесттэй, нэг талбар тутамд зөвхөн нэг "гадуурх" утга (`-1`, `+1`) шалгасан.

### Нэмэлт ажиглалт: Claude Haiku 5.5-ийн hallucination ([`docs/ai_prompts/extra_claude_haiku/`](docs/ai_prompts/extra_claude_haiku/))

Ижил prompt-оор Claude Haiku 5.5-аар (67 тест, 2 уналт) туршсан үед жинхэнэ hallucination гарсан:

| # | Тест | Юу болсон | Шийдвэр |
|---|---|---|---|
| H1 | `test_scholarship_boundary_tier_transitions` | `scholarship(3.79, 15) == 50`, `(3.8, 14) == 50`, `(3.39, 12) == 0`, `(3.4, 11) == 0` гэж хүлээсэн. Спецээр **70, 70, 50, 50** — "нэг шат буурвал дараагийн шат" гэж буруу таамагласан | 4 хүлээлтийг спецээр засав |
| H2 | `test_total_score_lab_validation_bug` | Эхний хагас нь зөв (`lab=41` → `ValueError`), харин дараа нь `assert total_score(5, 50, 5, 5, 15) == 80` гэж **алдаатай зан төлөвийг баталсан** — өөртэйгөө зөрчилдсөн | Тэр мөрийг хасаж, `xfail(strict=True)` |

### Асуулт: аль нэг AI нуугдсан алдааг олсон уу?

**Хоёулаа олсон.** AI 1 хариундаа "`total_score`-д `lab > 50` гэж шалгасан (спекд 0–40), алдааны мессеж нь 'Лаб 0-40' гэж зөрүүтэй" гэж шууд бичиж,
7 тестээр барьсан. Gemini тайлбар бичээгүй ч `lab=41`-ийг "гадуурх утга" болгон оруулснаар алдааг барьсан.
Энэ нь **специйг (docstring) өгсөн учраас л** боломжтой: AI код (`lab > 50`) ба спец ("лаб 0-40")-ийг харьцуулж,
эсвэл заагийг спецээс авч `40 + 1`-ийг туршсан. Спецгүйгээр зөвхөн кодыг өгвөл AI Pynguin шиг кодын одоогийн зан төлөвөөс "хүлээлт" гаргах тул
`lab=50` хүчинтэй гэж бичих байсан — Haiku-гийн H2 мөр, мөн түүний хамралтын давталт (доор) яг үүнийг харуулж байна.

### Хэмжүүрээр давталт (Лекц 13-ын мөчлөг)

AI 1 ба Gemini хоёулаа эхний хариугаараа line/branch **100%** хүрсэн тул хамралтын "дутуу мөр" үлдээгүй.
Тиймээс хэмжүүрийг нэг шат чангалж — **mutmut-ийн амьд үлдсэн мутантуудыг** Gemini-д хэлж давталт хийв.

1. Хэмжилт: `./run_mutmut.sh tests_ai2` (нуугдсан алдааны тестийг хасаж) → 107 мутантаас **80 алагдсан, 27 амьд**.
   Амьд үлдсэн 25 нь `ValueError`-ийн мессежийг өөрчилсөн мутант (`ValueError(None)`, `"XX...XX"`, том/жижиг үсэг),
   2 нь `lab > 50` → `lab >= 50`, `lab > 51` — lab-ийн дээд заагийн ойролцоо тест байхгүй.
2. Prompt ([`02_prompt_ai2_iteration.txt`](docs/ai_prompts/02_prompt_ai2_iteration.txt)): хамралт, уналт, амьд мутантуудын жагсаалт — нэг чатанд үргэлжлүүлэн.
3. Хариу ([`ai2_iteration_response.py`](docs/ai_prompts/ai2_iteration_response.py)): 31 шинэ тест —
   `pytest.raises(..., match=...)`-ээр бүх мессежийг, lab-ийг `0, 39, 40` (хүчинтэй) ба `41, 49, 50, 51, 52` (хүчингүй) утгуудаар.
4. Шинэ тестүүдээс 4 нь (`lab = 41, 49, 50` ба мессежийн `lab=41`) унасан — бүгд нуугдсан алдааг барьсан зөв тест → `xfail(strict=True)`.

| AI 2 — Gemini | Тест | Line % | Branch % | Mutation score |
|---|---|---|---|---|
| Давталтаас өмнө | 59 | 100% | 100% | 80 / 107 = **74.8%** |
| Давталтын дараа | 90 | 100% | 100% | 107 / 107 = **100%** |

**Ажиглалт:** хамралт хөдлөөгүй (100 → 100) ч mutation score 75% → 100% болсон — хамралт "ажилласан мөр"-ийг, mutation "шалгасан үр дүн"-г хэмждэг.
Gemini lab-ийн заагийг **спецээс** (40) авч 41, 49, 50-ийг хүчингүй гэж шалгасан тул нуугдсан алдааг 3 өөр утгаар дахин барьсан.
Гэхдээ мессежийн тестүүд нь спецэд байхгүй, кодоос хуулсан мөрүүдэд (`"Буруу оролт"`) уясан — хэрэгжүүлэлтэд хэт наалдсан, хэврэг тест.

#### Харьцуулахад: Claude Haiku-гийн хамралтын давталт

Haiku-гийн багц 97.4% / 96.7% байсан (`calc.py:63` — `raise ValueError("Лаб 0-40 хооронд")`, `62->63` салбар хамрагдаагүй).
Энэ мөрийг хэлж давталт хийлгэхэд ([prompt](docs/ai_prompts/extra_claude_haiku/haiku_iteration_prompt.txt), [хариу](docs/ai_prompts/extra_claude_haiku/haiku_iteration_response.md))
11 тест нэмж **100% / 100%** болсон — гэвч AI **кодыг** дагаж `lab > 50` салбарыг 51, 60, 100, 150-аар хамруулсан, 41..50-ийг огт шалгаагүй.
"Энэ мөрийг хамруул" гэсэн prompt AI-г хэрэгжүүлэлт рүү, "энэ мутантыг ал + спец" гэсэн prompt спец рүү чиглүүлсэн нь харагдав.
