import re
import pytest

import calc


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
        (5, 41, 5, 5, 15, r"^Лаб 0-40 хооронд$"),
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


@pytest.mark.parametrize("lab_invalid", [41, 49, 50, 51, 52])
def test_total_score_lab_above_max_raises_with_message(lab_invalid):
    with pytest.raises(ValueError, match=r"^Лаб 0-40 хооронд$"):
        calc.total_score(0, lab_invalid, 0, 0, 0)
