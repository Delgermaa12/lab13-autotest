"""Лаб 13 / Хэсэг B — calc.py-ийн шинж чанарт суурилсан тестүүд (Hypothesis).

Төрлүүд (Лекц 13-ын каталог):
  [МУЖ]      муж / инвариант          — гаралт заасан мужаас гарахгүй
  [ОЛОНЛОГ]  гаралтын олонлог          — гаралт зөвшөөрөгдсөн утгын олонлогт
  [ГЭРЭЭ]    алдааны гэрээ             — хүчингүй оролтод ValueError
  [МОНОТОН]  монотон шинж              — оролт өсвөл гаралт буурахгүй
  [МЕТАМОРФ] метаморф харьцаа          — оролтыг хувиргахад гаралт таамаглахуйц өөрчлөгдөнө
  [ORACLE]   тест oracle (спецификацийн загвар) — спецификацийг шууд кодолсон загвартай харьцуулах
"""

import math

import pytest
from hypothesis import given, assume, settings, strategies as st

import calc

VALID_SCORE = st.floats(min_value=0, max_value=100, allow_nan=False)
GRADES = {"A", "B", "C", "D", "F"}

# total_score-ийн хэсэг бүрийн СПЕЦИФИКАЦИЙН дээд хязгаар
LIMITS = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}


def spec_valid(**parts):
    """Спецификацийн дагуу оролт хүчинтэй эсэх (oracle)."""
    return all(0 <= parts[k] <= LIMITS[k] for k in LIMITS)


# ---------------------------------------------------------------- letter_grade

# [ОЛОНЛОГ]
@given(score=VALID_SCORE)
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in GRADES


# [МОНОТОН] — оноо өсөхөд үсгэн дүн муудахгүй
@given(a=VALID_SCORE, b=VALID_SCORE)
def test_letter_grade_monotonic(a, b):
    lo, hi = sorted((a, b))
    order = "FDCBA"
    assert order.index(calc.letter_grade(lo)) <= order.index(calc.letter_grade(hi))


# [ГЭРЭЭ] — 0-100-ийн гадуур ValueError
@given(score=st.one_of(st.floats(max_value=-1e-9, allow_nan=False, allow_infinity=False),
                       st.floats(min_value=100.000001, allow_nan=False, allow_infinity=False)))
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ------------------------------------------------------------------------ gpa

# [МУЖ] — голч үргэлж 0..4
@given(scores=st.lists(VALID_SCORE, min_size=1, max_size=30))
def test_gpa_in_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


# [МЕТАМОРФ] — жагсаалтын дарааллыг солих, эсвэл бүхэлд нь давхарлахад голч өөрчлөгдөхгүй
@given(scores=st.lists(VALID_SCORE, min_size=1, max_size=30), data=st.data())
def test_gpa_metamorphic_permutation_and_duplication(scores, data):
    base = calc.gpa(scores)
    shuffled = data.draw(st.permutations(scores))
    assert math.isclose(calc.gpa(shuffled), base)
    assert math.isclose(calc.gpa(scores + scores), base)


# [ГЭРЭЭ] — хоосон жагсаалт
def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


# ---------------------------------------------------------------- scholarship

GPA_VAL = st.floats(min_value=0, max_value=4, allow_nan=False)
CREDITS = st.integers(min_value=0, max_value=40)


# [ОЛОНЛОГ]
@given(g=GPA_VAL, c=CREDITS, v=st.booleans())
def test_scholarship_in_valid_set(g, c, v):
    assert calc.scholarship(g, c, v) in {0, 50, 70, 100}


# [МОНОТОН] — голч эсвэл кредит өсөхөд тэтгэлэг буурахгүй
@given(g1=GPA_VAL, g2=GPA_VAL, c1=CREDITS, c2=CREDITS)
def test_scholarship_monotonic(g1, g2, c1, c2):
    g_lo, g_hi = sorted((g1, g2))
    c_lo, c_hi = sorted((c1, c2))
    assert calc.scholarship(g_lo, c_lo, False) <= calc.scholarship(g_hi, c_hi, False)


# [ИНВАРИАНТ] — зөрчилтэй бол үргэлж 0
@given(g=GPA_VAL, c=CREDITS)
def test_scholarship_violation_always_zero(g, c):
    assert calc.scholarship(g, c, True) == 0


# [ГЭРЭЭ] — gpa 0-4, credits 0+ гадуур бол ValueError
@given(g=st.floats(min_value=-10, max_value=10, allow_nan=False),
       c=st.integers(min_value=-20, max_value=40), v=st.booleans())
def test_scholarship_invalid_raises(g, c, v):
    assume(not (0 <= g <= 4 and c >= 0))
    with pytest.raises(ValueError):
        calc.scholarship(g, c, v)


# ---------------------------------------------------------------- total_score
# ЧУХАЛ: мужийг спецификациас ӨРГӨН (-5..60) авч үүсгэнэ.

WIDE = st.integers(min_value=-5, max_value=60)


# [МУЖ] + [ГЭРЭЭ] — хүчинтэй бол 0..100, хүчингүй бол ValueError
@given(att=WIDE, lab=WIDE, quiz1=WIDE, quiz2=WIDE, exam=WIDE)
def test_total_score_range_or_value_error(att, lab, quiz1, quiz2, exam):
    parts = dict(att=att, lab=lab, quiz1=quiz1, quiz2=quiz2, exam=exam)
    if spec_valid(**parts):
        assert 0 <= calc.total_score(**parts) <= 100
    else:
        with pytest.raises(ValueError):
            calc.total_score(**parts)


# [ORACLE] — хүчинтэй мужид нийлбэртэй тэнцүү
@given(att=st.integers(0, 10), lab=st.integers(0, 40), quiz1=st.integers(0, 10),
       quiz2=st.integers(0, 10), exam=st.integers(0, 30))
def test_total_score_is_sum_inside_spec(att, lab, quiz1, quiz2, exam):
    assert calc.total_score(att, lab, quiz1, quiz2, exam) == att + lab + quiz1 + quiz2 + exam


# [МЕТАМОРФ] — нэг хэсгийг +1 болгоход нийт оноо яг +1 өснө (хүчинтэй хэвээр бол)
@given(att=st.integers(0, 10), lab=st.integers(0, 40), quiz1=st.integers(0, 10),
       quiz2=st.integers(0, 10), exam=st.integers(0, 30),
       key=st.sampled_from(sorted(LIMITS)))
def test_total_score_metamorphic_plus_one(att, lab, quiz1, quiz2, exam, key):
    parts = dict(att=att, lab=lab, quiz1=quiz1, quiz2=quiz2, exam=exam)
    assume(parts[key] + 1 <= LIMITS[key])
    bumped = {**parts, key: parts[key] + 1}
    assert calc.total_score(**bumped) == calc.total_score(**parts) + 1


# [ГЭРЭЭ] — илүү ухаалаг үүсгэлт: бусад 4 талбар хүчинтэй, ЗӨВХӨН нэг талбарыг
# -5..60 өргөн мужаас авна. Дээрх жигд -5..60 тест 5 талбарыг зэрэг санамсаргүй
# авдаг тул "бусад нь хүчинтэй, lab нь 41..50" гэсэн жижиг бүс рүү бараг ордоггүй.
# max_examples-ийг 1000 болгож, хайлтын төсвийг нэмэв.
@settings(max_examples=1000)
@given(att=st.integers(0, 10), lab=st.integers(0, 40), quiz1=st.integers(0, 10),
       quiz2=st.integers(0, 10), exam=st.integers(0, 30),
       key=st.sampled_from(sorted(LIMITS)), wild=WIDE)
def test_total_score_single_field_out_of_spec_raises(att, lab, quiz1, quiz2, exam, key, wild):
    parts = dict(att=att, lab=lab, quiz1=quiz1, quiz2=quiz2, exam=exam)
    parts[key] = wild
    if spec_valid(**parts):
        assert 0 <= calc.total_score(**parts) <= 100
    else:
        with pytest.raises(ValueError):
            calc.total_score(**parts)
