Шалгалтын нэг файл — **зориудын алдааг** `total_score`-ийн `lab` зааг (0–50 гэж бичигдсэн, спекд 0–40) болон түүнээс үүдэх "буцах утга ҮРГЭЛЖ 0–100" гэрээний эвдрэл дээр барих тестүүдтэй:

```python
"""Лаб 13: calc модулийн pytest тестүүд (спецификаци = oracle).

Зарчим: тест нь МОДУЛИЙН кодыг бус, docstring-д бичигдсэн СПЕЦИФИКАЦИЙГ
шалгана. Тиймээс зориудаар суулгасан алдаа (lab-ийн дээд зааг) унана.
"""

import itertools

import pytest

import calc


# ---------------------------------------------------------------- letter_grade

class TestLetterGrade:
    @pytest.mark.parametrize(
        "score, expected",
        [
            # зааг доод тал (inclusive)
            (90, "A"),
            (80, "B"),
            (70, "C"),
            (60, "D"),
            (0, "F"),
            # зааг дээд тал
            (100, "A"),
            (89.99, "B"),
            (79.99, "C"),
            (69.99, "D"),
            (59.99, "F"),
            # дундаж тохиолдлууд
            (95, "A"),
            (85.5, "B"),
            (73, "C"),
            (61.2, "D"),
            (12.5, "F"),
        ],
    )
    def test_valid_scores(self, score, expected):
        assert calc.letter_grade(score) == expected

    @pytest.mark.parametrize("score", [-0.01, -1, -100, 100.01, 101, 1000])
    def test_out_of_range_raises(self, score):
        with pytest.raises(ValueError):
            calc.letter_grade(score)

    @pytest.mark.parametrize("score", [0, 100])
    def test_inclusive_bounds_do_not_raise(self, score):
        calc.letter_grade(score)  # ValueError гарах ёсгүй

    def test_bool_is_accepted_as_number(self):
        # bool нь int-ийн дэд төрөл: True == 1 -> "F"
        assert calc.letter_grade(True) == "F"


# ------------------------------------------------------------------------- gpa

class TestGpa:
    @pytest.mark.parametrize(
        "scores, expected",
        [
            ([95], 4.0),
            ([85], 3.0),
            ([75], 2.0),
            ([65], 1.0),
            ([0], 0.0),
            ([90, 80], 3.5),
            ([100, 0], 2.0),
            ([90, 80, 70, 60, 0], 2.0),
            ([89.99, 90], 3.5),  # зааг хоёр тал
        ],
    )
    def test_average_points(self, scores, expected):
        assert calc.gpa(scores) == pytest.approx(expected)

    @pytest.mark.parametrize("empty", [[], (), set()])
    def test_empty_raises(self, empty):
        with pytest.raises(ValueError):
            calc.gpa(empty)

    def test_none_raises(self):
        with pytest.raises(ValueError):
            calc.gpa(None)

    @pytest.mark.parametrize("bad", [[-1], [101], [90, 150], [50, -0.5]])
    def test_invalid_member_score_propagates_valueerror(self, bad):
        with pytest.raises(ValueError):
            calc.gpa(bad)

    def test_result_always_within_0_and_4(self):
        for combo in itertools.combinations_with_replacement([0, 65, 75, 85, 95], 3):
            assert 0.0 <= calc.gpa(list(combo)) <= 4.0

    def test_accepts_any_iterable_sequence(self):
        assert calc.gpa((95, 85)) == pytest.approx(3.5)


# ----------------------------------------------------------------- scholarship

class TestScholarship:
    @pytest.mark.parametrize(
        "gpa_val, credits, expected",
        [
            # 100%-ийн зааг
            (3.8, 15, 100),
            (4.0, 20, 100),
            # 15 кредит хүрэхгүй -> дараагийн шат
            (3.8, 14, 70),
            (4.0, 12, 70),
            # 70%-ийн зааг
            (3.4, 12, 70),
            (3.79, 12, 70),
            # кредит хүрэхгүй -> 50
            (3.4, 11, 50),
            (3.8, 11, 50),
            # 50%-ийн зааг
            (3.0, 0, 50),
            (3.39, 0, 50),
            # хасагдах
            (2.99, 20, 0),
            (0.0, 0, 0),
            (2.0, 15, 0),
        ],
    )
    def test_no_violation(self, gpa_val, credits, expected):
        assert calc.scholarship(gpa_val, credits, False) == expected

    @pytest.mark.parametrize(
        "gpa_val, credits",
        [(4.0, 20), (3.8, 15), (3.4, 12), (3.0, 0), (0.0, 0)],
    )
    def test_violation_always_zero(self, gpa_val, credits):
        assert calc.scholarship(gpa_val, credits, True) == 0

    @pytest.mark.parametrize("gpa_val", [-0.01, -1, 4.01, 5, 100])
    def test_invalid_gpa_raises(self, gpa_val):
        with pytest.raises(ValueError):
            calc.scholarship(gpa_val, 15, False)

    @pytest.mark.parametrize("credits", [-0.01, -1, -100])
    def test_negative_credits_raises(self, credits):
        with pytest.raises(ValueError):
            calc.scholarship(3.9, credits, False)

    @pytest.mark.parametrize("has_violation", [True, False])
    def test_validation_precedes_violation_shortcut(self, has_violation):
        # Буруу оролт нь зөрчилтэй ч бай, үгүй ч бай ValueError
        with pytest.raises(ValueError):
            calc.scholarship(4.5, 15, has_violation)
        with pytest.raises(ValueError):
            calc.scholarship(3.9, -1, has_violation)

    @pytest.mark.parametrize("credits", [0, 12, 15, 1000])
    def test_result_is_one_of_allowed_amounts(self, credits):
        for gpa_val in (0, 1.5, 2.99, 3.0, 3.4, 3.8, 4.0):
            assert calc.scholarship(gpa_val, credits, False) in {0, 50, 70, 100}

    def test_monotonic_in_gpa(self):
        # GPA өсөхөд тэтгэлэг буурах ёсгүй
        amounts = [calc.scholarship(g / 10, 15, False) for g in range(0, 41)]
        assert amounts == sorted(amounts)


# ----------------------------------------------------------------- total_score

VALID_MAX = dict(att=10, lab=40, quiz1=10, quiz2=10, exam=30)


class TestTotalScore:
    @pytest.mark.parametrize(
        "args, expected",
        [
            ((0, 0, 0, 0, 0), 0),
            ((10, 40, 10, 10, 30), 100),  # спекийн дагуух хамгийн их = 100
            ((8, 35, 9, 7, 25), 84),
            ((10, 0, 0, 0, 0), 10),
            ((0, 40, 0, 0, 0), 40),
            ((0, 0, 0, 0, 30), 30),
            ((5.5, 20.25, 5, 5, 15), 50.75),
        ],
    )
    def test_valid_sums(self, args, expected):
        assert calc.total_score(*args) == pytest.approx(expected)

    @pytest.mark.parametrize("field", list(VALID_MAX))
    @pytest.mark.parametrize("delta", [-0.01, -1, -50])
    def test_negative_component_raises(self, field, delta):
        args = dict(VALID_MAX, **{field: delta})
        with pytest.raises(ValueError):
            calc.total_score(**args)

    @pytest.mark.parametrize(
        "field, over",
        [
            ("att", 10.01),
            ("att", 11),
            ("lab", 40.01),  # <-- алдаа: модуль 50 хүртэл зөвшөөрдөг
            ("lab", 41),     # <-- алдаа
            ("lab", 50),     # <-- алдаа
            ("quiz1", 10.01),
            ("quiz2", 11),
            ("exam", 30.01),
            ("exam", 31),
        ],
    )
    def test_above_upper_bound_raises(self, field, over):
        """Спекийн дээд заагаас хэтэрсэн оролт ValueError өгөх ёстой.

        lab > 40 тохиолдлууд унах нь зориудын алдааг (`lab > 50` гэж
        бичигдсэн) баталж байна.
        """
        args = dict(VALID_MAX, **{field: over})
        with pytest.raises(ValueError):
            calc.total_score(**args)

    @pytest.mark.parametrize("field", list(VALID_MAX))
    def test_exact_upper_bound_accepted(self, field):
        calc.total_score(**VALID_MAX)  # бүх зааг нь хүчинтэй

    def test_sum_equals_components(self):
        parts = (7, 31, 8, 6, 22)
        assert calc.total_score(*parts) == sum(parts)

    # ------- гэрээ: буцах утга ҮРГЭЛЖ 0-100 (зориудын алдааг барих тест) -------

    @pytest.mark.parametrize("att", [0, 5, 10])
    @pytest.mark.parametrize("lab", [0, 20, 40, 45, 50])
    @pytest.mark.parametrize("quiz", [0, 10])
    @pytest.mark.parametrize("exam", [0, 30])
    def test_accepted_input_never_exceeds_100(self, att, lab, quiz, exam):
        """Функц оролтыг ЗӨВШӨӨРВӨЛ буцах утга 0-100 хооронд байх ёстой.

        lab=45/50 нь ValueError өгөхгүй бөгөөд 100-аас их нийлбэр буцаадаг —
        энэ нь спецификацийн "ҮРГЭЛЖ 0-100" гэрээг зөрчиж байна.
        """
        try:
            result = calc.total_score(att, lab, quiz, quiz, exam)
        except ValueError:
            pytest.skip("оролтыг зөвшөөрөөгүй — гэрээ хамаарахгүй")
        assert 0 <= result <= 100

    def test_max_accepted_total_is_100(self):
        # Хүчинтэй бүх бүрэлдэхүүний дээд нийлбэр яг 100 байх ёстой
        assert calc.total_score(10, 40, 10, 10, 30) == 100
        with pytest.raises(ValueError):
            calc.total_score(10, 50, 10, 10, 30)  # 110 -> зөвшөөрөгдөх ёсгүй


# ----------------------------------------------------- модулиуд хоорондын нэгтгэл

class TestIntegration:
    @pytest.mark.parametrize(
        "parts, expected_letter",
        [
            ((10, 40, 10, 10, 30), "A"),
            ((9, 35, 9, 9, 25), "B"),
            ((8, 30, 7, 7, 20), "C"),
            ((7, 25, 6, 6, 16), "D"),
            ((2, 10, 2, 2, 5), "F"),
        ],
    )
    def test_total_feeds_letter_grade(self, parts, expected_letter):
        assert calc.letter_grade(calc.total_score(*parts)) == expected_letter

    def test_full_pipeline_total_to_scholarship(self):
        totals = [calc.total_score(10, 40, 10, 10, 30), calc.total_score(9, 36, 9, 9, 27)]
        gpa_val = calc.gpa(totals)
        assert gpa_val == pytest.approx(4.0)
        assert calc.scholarship(gpa_val, 15, False) == 100
        assert calc.scholarship(gpa_val, 15, True) == 0
```

Хоёр зүйлийг онцолъё:

- **Зориудын алдаа:** `total_score`-д `lab > 50` гэж шалгасан (спекд 0–40), алдааны мессеж нь "Лаб 0-40" гэж зөрүүтэй. Үүнийг `test_above_upper_bound_raises[lab-*]` шууд барина.
- **Автомат арга:** заагийн параметржүүлсэн тест нь нэг зааг унасныг хэлнэ, харин `test_accepted_input_never_exceeds_100` төрлийн **инвариант/property тест** (зөвшөөрсөн оролт бүр 0–100 буцаана) нь алдааны *үр дагаврыг* барих учир илүү хүчтэй — зааг тус бүрийг гараар бичихгүйгээр гэрээний зөрчлийг олдог. `lab`-ийн шалгалтыг `lab > 40` болгож засмагц бүх тест өнгөрнө.
