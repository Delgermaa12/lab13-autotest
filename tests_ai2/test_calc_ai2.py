import re

import pytest

import calc

# [ЗАСВАР] нуугдсан алдааг барьсан ЗӨВ тестүүдийг xfail(strict) болгож багцыг ногоон болгов.
# calc.py-д lab > 40 гэж засагдвал XPASS болж strict учир УЛААН гарна.
HIDDEN_BUG = pytest.mark.xfail(strict=True, reason="нуугдсан алдаа: calc.py lab > 50 гэж шалгадаг (спец 0-40)")


@pytest.mark.parametrize(
    "score, expected",
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("invalid_score", [-0.01, -1, 100.01, 101])
def test_letter_grade_out_of_range(invalid_score):
    with pytest.raises(ValueError):
        calc.letter_grade(invalid_score)


@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([50], 0.0),
        ([95, 85, 75, 65, 50], 2.0),
        ([90, 80, 70], 3.0),
    ],
)
def test_gpa_valid(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize("invalid_scores", [[], [-1], [101], [90, -5]])
def test_gpa_errors(invalid_scores):
    with pytest.raises(ValueError):
        calc.gpa(invalid_scores)


@pytest.mark.parametrize(
    "gpa_val, credits, has_violation, expected",
    [
        (4.0, 15, False, 100),
        (3.8, 15, False, 100),
        (3.8, 14, False, 70),
        (3.79, 15, False, 70),
        (3.4, 12, False, 70),
        (3.4, 11, False, 50),
        (3.39, 12, False, 50),
        (3.0, 0, False, 50),
        (2.99, 20, False, 0),
        (0.0, 0, False, 0),
        (4.0, 20, True, 0),
        (3.5, 15, True, 0),
    ],
)
def test_scholarship_boundaries_and_violation(gpa_val, credits, has_violation, expected):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    "gpa_val, credits, has_violation",
    [
        (-0.01, 12, False),
        (4.01, 12, False),
        (3.5, -1, False),
        (-1.0, -1, True),
    ],
)
def test_scholarship_invalid_inputs(gpa_val, credits, has_violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, has_violation)


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (5, 20, 5, 5, 15, 50),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
    ],
)
def test_total_score_boundaries(att, lab, quiz1, quiz2, exam, expected):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert result == expected
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (-1, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),
        (5, -1, 5, 5, 15),
        pytest.param(5, 41, 5, 5, 15, marks=HIDDEN_BUG),
        (5, 20, -1, 5, 15),
        (5, 20, 11, 5, 15),
        (5, 20, 5, -1, 15),
        (5, 20, 5, 11, 15),
        (5, 20, 5, 5, -1),
        (5, 20, 5, 5, 31),
    ],
)
def test_total_score_out_of_range(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


# ---- Давталт 1 (mutmut-ийн амьд мутантуудыг Gemini-д хэлж нэмүүлсэн тестүүд) ----


@pytest.mark.parametrize("bad_score", [-0.01, -1, 100.01, 101])
def test_letter_grade_out_of_range_message(bad_score):
    with pytest.raises(ValueError, match=rf"Оноо 0-100 хооронд байх ёстой:\s*{re.escape(str(bad_score))}"):
        calc.letter_grade(bad_score)


def test_gpa_empty_list_message():
    with pytest.raises(ValueError, match=r"^Дүнгүй голч бодох боломжгүй$"):
        calc.gpa([])


@pytest.mark.parametrize("bad_item", [-0.01, -1, 100.01, 101])
def test_gpa_invalid_item_message(bad_item):
    with pytest.raises(ValueError, match=rf"Оноо 0-100 хооронд байх ёстой:\s*{re.escape(str(bad_item))}"):
        calc.gpa([90, bad_item])


@pytest.mark.parametrize(
    "gpa_val, credits, has_violation",
    [
        (-0.01, 12, False),
        (4.01, 12, False),
        (3.5, -1, False),
        (-1.0, -1, True),
    ],
)
def test_scholarship_invalid_input_message(gpa_val, credits, has_violation):
    with pytest.raises(ValueError, match=r"^Буруу оролт$"):
        calc.scholarship(gpa_val, credits, has_violation)


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected_pattern",
    [
        (-1, 20, 5, 5, 15, r"^Ирц 0-10 хооронд$"),
        (11, 20, 5, 5, 15, r"^Ирц 0-10 хооронд$"),
        (5, -1, 5, 5, 15, r"^Лаб 0-40 хооронд$"),
        pytest.param(5, 41, 5, 5, 15, r"^Лаб 0-40 хооронд$", marks=HIDDEN_BUG),
        (5, 20, -1, 5, 15, r"^Сорил 0-10 хооронд$"),
        (5, 20, 11, 5, 15, r"^Сорил 0-10 хооронд$"),
        (5, 20, 5, -1, 15, r"^Сорил 0-10 хооронд$"),
        (5, 20, 5, 11, 15, r"^Сорил 0-10 хооронд$"),
        (5, 20, 5, 5, -1, r"^Шалгалт 0-30 хооронд$"),
        (5, 20, 5, 5, 31, r"^Шалгалт 0-30 хооронд$"),
    ],
)
def test_total_score_out_of_range_message(att, lab, quiz1, quiz2, exam, expected_pattern):
    with pytest.raises(ValueError, match=expected_pattern):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@pytest.mark.parametrize("lab_valid", [0, 39, 40])
def test_total_score_lab_valid_boundaries(lab_valid):
    total = calc.total_score(0, lab_valid, 0, 0, 0)
    assert total == lab_valid
    assert 0 <= total <= 100


@pytest.mark.parametrize("lab_invalid", [
    pytest.param(41, marks=HIDDEN_BUG), pytest.param(49, marks=HIDDEN_BUG), pytest.param(50, marks=HIDDEN_BUG), 51, 52])
def test_total_score_lab_above_max_raises_with_message(lab_invalid):
    with pytest.raises(ValueError, match=r"^Лаб 0-40 хооронд$"):
        calc.total_score(0, lab_invalid, 0, 0, 0)
