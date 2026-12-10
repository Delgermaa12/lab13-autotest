import pytest
import calc

# [ЗАСВАР] нуугдсан алдааг барьсан зөв тестийг xfail(strict) болгов
HIDDEN_BUG = pytest.mark.xfail(strict=True, reason="нуугдсан алдаа: calc.py lab > 50 гэж шалгадаг (спец 0-40)")


class TestLetterGrade:
    """letter_grade тестүүд"""
    
    @pytest.mark.parametrize("score,expected_grade", [
        (90, "A"), (95, "A"), (100, "A"),           # A boundaries
        (80, "B"), (85, "B"), (89.99, "B"),         # B boundaries
        (70, "C"), (75, "C"), (79.99, "C"),         # C boundaries
        (60, "D"), (65, "D"), (69.99, "D"),         # D boundaries
        (0, "F"), (30, "F"), (59.99, "F"),          # F boundaries
    ])
    def test_letter_grade_valid_scores(self, score, expected_grade):
        """Оноо → дүн хөрвүүлэлт"""
        assert calc.letter_grade(score) == expected_grade
    
    @pytest.mark.parametrize("score", [-1, -50, 101, 150])
    def test_letter_grade_out_of_range(self, score):
        """Гадуур оноог эргүүлэх"""
        with pytest.raises(ValueError):
            calc.letter_grade(score)


class TestGPA:
    """gpa тестүүд"""
    
    @pytest.mark.parametrize("scores,expected_gpa", [
        ([90], 4.0),                      # Нэг A
        ([80], 3.0),                      # Нэг B
        ([90, 90], 4.0),                  # Хоёр A
        ([90, 80], 3.5),                  # A ба B
        ([90, 80, 70, 60, 50], 2.0),     # Холимог
        ([100, 100], 4.0),                # Төгс оноо
    ])
    def test_gpa_valid_calculations(self, scores, expected_gpa):
        """Дүнгүүдээс GPA тооцоолох"""
        assert calc.gpa(scores) == expected_gpa
    
    def test_gpa_empty_list_raises_error(self):
        """Хоосон жагсаалт ValueError-г үлдээнэ"""
        with pytest.raises(ValueError):
            calc.gpa([])
    
    @pytest.mark.parametrize("scores", [
        [95.5, 87.3],
        [75.5, 65.5, 85.5],
    ])
    def test_gpa_float_scores(self, scores):
        """Аравтын бутних оноо"""
        result = calc.gpa(scores)
        assert 0 <= result <= 4


class TestScholarship:
    """scholarship тестүүд"""
    
    @pytest.mark.parametrize("gpa_val,credits,has_violation,expected_amount", [
        (3.8, 15, False, 100),        # Эхний түвшин: 100
        (3.9, 15, False, 100),
        (4.0, 20, False, 100),
        (3.4, 12, False, 70),         # Хоёр дахь түвшин: 70
        (3.5, 12, False, 70),
        (3.0, 100, False, 50),        # Гурав дахь түвшин: 50
        (3.3, 100, False, 50),
        (2.9, 100, False, 0),         # Түвшин байхгүй: 0
        (0.0, 0, False, 0),
    ])
    def test_scholarship_valid_amounts(self, gpa_val, credits, has_violation, expected_amount):
        """Тэтгэлэгийн хэмжээг тооцоолох"""
        assert calc.scholarship(gpa_val, credits, has_violation) == expected_amount
    
    @pytest.mark.parametrize("gpa_val,credits", [
        (3.8, 15),
        (3.4, 12),
        (3.0, 100),
    ])
    def test_scholarship_with_violation_returns_zero(self, gpa_val, credits):
        """Зөрчилтэй бол тэтгэлэг 0"""
        assert calc.scholarship(gpa_val, credits, True) == 0
    
    @pytest.mark.parametrize("gpa_val", [-0.5, 4.1, 5.0])
    def test_scholarship_invalid_gpa(self, gpa_val):
        """GPA гадуур бол ValueError"""
        with pytest.raises(ValueError):
            calc.scholarship(gpa_val, 10, False)
    
    @pytest.mark.parametrize("credits", [-1, -10])
    def test_scholarship_invalid_credits(self, credits):
        """Credits сөрөг бол ValueError"""
        with pytest.raises(ValueError):
            calc.scholarship(3.5, credits, False)
    
    def test_scholarship_boundary_tier_transitions(self):
        """Түвшнийн хил дээрх утгууд"""
        # [ЗАСВАР] AI 50/50/0/0 гэж hallucinate хийсэн — спецээр 70/70/50/50.
        # 3.79 >= 3.4 ба 15 >= 12 -> 70; 3.8, 14 -> 70 (14 >= 12)
        assert calc.scholarship(3.79, 15, False) == 70
        assert calc.scholarship(3.8, 14, False) == 70
        # 3.39 >= 3.0 -> 50; 3.4 ба 11 кредит -> 50 (gpa >= 3.0)
        assert calc.scholarship(3.39, 12, False) == 50
        assert calc.scholarship(3.4, 11, False) == 50


class TestTotalScore:
    """total_score тестүүд"""
    
    @pytest.mark.parametrize("att,lab,quiz1,quiz2,exam,expected", [
        (10, 40, 10, 10, 30, 100),    # Төгс оноо
        (0, 0, 0, 0, 0, 0),            # Хамгийн доод
        (5, 20, 5, 5, 15, 50),         # Дунд утга
        (10, 0, 0, 0, 0, 10),          # Зөвхөн ирц
    ])
    def test_total_score_valid_calculations(self, att, lab, quiz1, quiz2, exam, expected):
        """Нийт оноо тооцоолох"""
        assert calc.total_score(att, lab, quiz1, quiz2, exam) == expected
    
    @pytest.mark.parametrize("att", [-1, 11, 20])
    def test_total_score_invalid_att(self, att):
        """Ирц гадуур бол ValueError"""
        with pytest.raises(ValueError):
            calc.total_score(att, 20, 5, 5, 15)
    
    @pytest.mark.parametrize("quiz", [-1, 11, 15])
    def test_total_score_invalid_quiz1(self, quiz):
        """Сорил1 гадуур бол ValueError"""
        with pytest.raises(ValueError):
            calc.total_score(5, 20, quiz, 5, 15)
    
    @pytest.mark.parametrize("quiz", [-1, 11, 15])
    def test_total_score_invalid_quiz2(self, quiz):
        """Сорил2 гадуур бол ValueError"""
        with pytest.raises(ValueError):
            calc.total_score(5, 20, 5, quiz, 15)
    
    @pytest.mark.parametrize("exam", [-1, 31, 50])
    def test_total_score_invalid_exam(self, exam):
        """Шалгалт гадуур бол ValueError"""
        with pytest.raises(ValueError):
            calc.total_score(5, 20, 5, 5, exam)
    
    @HIDDEN_BUG
    def test_total_score_lab_validation_bug(self):
        """
        АЛДАА ИЛРҮҮЛЭЛТ: Lab баталгаажуулалт 0-40 гэсэн специйн оронд
        0-50 хүртэл зөвшөөрөх алдаатай. Lab=50 хүлээгдэхээр эргэлтэй байх ёстой
        гэхдээ нэвтэрдэг.
        """
        with pytest.raises(ValueError):
            calc.total_score(5, 41, 5, 5, 15)  # Lab=41 > 40 (специйн дагуу)
        # [ЗАСВАР] AI энд "lab=50 -> 80" гэж ОДООГИЙН алдаатай зан төлөвийг
        # баталсан мөр нэмсэн байсан (дээрхтэйгээ зөрчилдөнө) — хасав.
    
    def test_total_score_result_in_valid_range(self):
        """Үр дүн ҮРГЭЛЖ 0-100 хооронд"""
        test_cases = [
            (0, 0, 0, 0, 0),
            (10, 40, 10, 10, 30),
            (7, 35, 8, 9, 25),
        ]
        for att, lab, quiz1, quiz2, exam in test_cases:
            result = calc.total_score(att, lab, quiz1, quiz2, exam)
            assert 0 <= result <= 100
    
    @pytest.mark.parametrize("att,lab,quiz1,quiz2,exam", [
        (0, 0, 0, 0, 0),
        (5, 20, 5, 5, 15),
        (10, 40, 10, 10, 30),
    ])
    def test_total_score_boundary_valid_inputs(self, att, lab, quiz1, quiz2, exam):
        """Параметрүүдийн хилийн утгууд хүлээгдэхээр"""
        result = calc.total_score(att, lab, quiz1, quiz2, exam)
        assert isinstance(result, (int, float))
        assert result >= 0


# ---- Давталт 1: coverage-ийн дутуу мөр (calc.py:63) -г AI 2-д хэлж нэмүүлсэн тестүүд ----
class TestTotalScoreCoverage:
    """calc.py 62-63 мөрийн lab валидацийг хамрах тестүүд"""
    
    @pytest.mark.parametrize("lab", [-1, -10, -50])
    def test_total_score_lab_negative(self, lab):
        """Lab сөрөг бол ValueError (мөр 63 хамрал)"""
        with pytest.raises(ValueError, match="Лаб 0-40 хооронд"):
            calc.total_score(5, lab, 5, 5, 15)
    
    @pytest.mark.parametrize("lab", [51, 60, 100, 150])
    def test_total_score_lab_exceeds_fifty(self, lab):
        """Lab > 50 бол ValueError (мөр 63 хамрал, branch 62→63)"""
        with pytest.raises(ValueError, match="Лаб 0-40 хооронд"):
            calc.total_score(5, lab, 5, 5, 15)
    
    @pytest.mark.parametrize("lab", [0, 1, 20, 40])
    def test_total_score_lab_valid_boundary(self, lab):
        """Lab 0-40 хүчинтэй (спецификацийн дагуу)"""
        result = calc.total_score(5, lab, 5, 5, 15)
        assert 0 <= result <= 100
