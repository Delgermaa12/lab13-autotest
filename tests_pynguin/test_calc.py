#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_39 = calc_.gpa(scores=b"W")
    assert var_39 == pytest.approx(3.0, abs=0.01, rel=0.01)


def test_1():
    var_39 = calc_.gpa(scores=b"W")
    assert var_39 == pytest.approx(3.0, abs=0.01, rel=0.01)
    var_56 = calc_.scholarship(gpa_val=var_39, credits=var_39, has_violation={})
    assert var_56 == 50


def test_2():
    with pytest.raises(ValueError):
        calc_.gpa(
            scores=b"\x1cw\x94b\xecs\xbc'\xd2\x1a\x01\xe7\x89\x03\x1b/\xad\xbe\x1a"
        )


def test_3():
    with pytest.raises(ValueError):
        calc_.gpa(scores={False, -376, -873.07})


def test_4():
    var_39 = calc_.gpa(scores=b"W")
    assert var_39 == pytest.approx(3.0, abs=0.01, rel=0.01)
    var_56 = calc_.scholarship(gpa_val=var_39, credits=True, has_violation=var_39)
    assert var_56 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_56)


def test_5():
    var_39 = True
    var_89 = calc_.total_score(
        att=var_39, lab=var_39, quiz1=var_39, quiz2=var_39, exam=var_39
    )
    assert var_89 == 5


def test_6():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-970.9,
            lab={},
            quiz1=[1, -1306.16, "A"],
            quiz2={10},
            exam={-1610.87, "Шалгалт 0-30 хоорондDBЛаб 0-40 хооронд", -1648},
        )


def test_7():
    var_1 = object
    with pytest.raises(ValueError):
        calc_.total_score(att=100, lab=var_1, quiz1=var_1, quiz2=var_1, exam=False)


def test_8():
    var_39 = True
    var_84 = calc_.total_score(
        att=var_39, lab=var_39, quiz1=var_39, quiz2=var_39, exam=var_39
    )
    assert var_84 == 5
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_84, credits=tuple, has_violation=var_39)


def test_9():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-54, credits=None, has_violation={})


def test_10():
    var_39 = calc_.gpa(scores=b"W")
    assert var_39 == pytest.approx(3.0, abs=0.01, rel=0.01)
    var_56 = calc_.scholarship(gpa_val=var_39, credits=var_39, has_violation=bool)
    assert var_56 == 0


def test_11():
    var_39 = calc_.gpa(scores=b"W")
    assert var_39 == pytest.approx(3.0, abs=0.01, rel=0.01)
    var_62 = int
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_39, lab=-3033.94, quiz1=var_39, quiz2=var_62, exam=-660
        )


def test_12():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"a<]\x99VW\xfb")


def test_13():
    var_39 = calc_.gpa(scores=b"W")
    assert var_39 == pytest.approx(3.0, abs=0.01, rel=0.01)
    var_56 = calc_.scholarship(gpa_val=var_39, credits=var_39, has_violation={})
    assert var_56 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_39,
            lab=var_39,
            quiz1=var_56,
            quiz2=False,
            exam=complex(-1775.3081, -1977.7),
        )


def test_14():
    var_39 = calc_.gpa(scores={3.8})
    assert var_39 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_56 = calc_.scholarship(gpa_val=var_39, credits=True, has_violation=var_39)
    assert var_56 == 0


def test_15():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"FA\xb3c\x12M\xf5]\x07\x04\xbd")


def test_16():
    var_39 = calc_.gpa(scores=b"W")
    assert var_39 == pytest.approx(3.0, abs=0.01, rel=0.01)
    var_56 = calc_.scholarship(gpa_val=var_39, credits=var_39, has_violation={})
    assert var_56 == 50
    with pytest.raises(ValueError):
        calc_.total_score(att=var_39, lab=var_56, quiz1=-1253, quiz2=-1180, exam=var_39)


def test_17():
    var_39 = False
    var_78 = calc_.scholarship(gpa_val=var_39, credits=var_39, has_violation={})
    assert var_78 == 0
    var_83 = calc_.gpa
    with pytest.raises(ValueError):
        calc_.total_score(att=var_78, lab=2438, quiz1="C-B", quiz2={False}, exam=var_83)


def test_18():
    var_39 = False
    var_90 = calc_.total_score(
        att=var_39, lab=var_39, quiz1=var_39, quiz2=var_39, exam=var_39
    )
    assert var_90 == 0
    var_91 = abs
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_90, credits=-1401.23, has_violation=var_91)


def test_19():
    var_39 = True
    with pytest.raises(ValueError):
        calc_.total_score(att=var_39, lab=var_39, quiz1=var_39, quiz2=var_39, exam=144)


def test_20():
    var_39 = False
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_39, lab=var_39, quiz1=var_39, quiz2=-1452.93, exam=-1039.05
        )


def test_21():
    var_39 = calc_.gpa(scores=b"W")
    assert var_39 == pytest.approx(3.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_39,
            lab=var_39,
            quiz1=var_39,
            quiz2=1869.92,
            exam=complex(-190.5, -2432.284),
        )


def test_22():
    var_39 = False
    with pytest.raises(ValueError):
        calc_.total_score(att=var_39, lab=True, quiz1=False, quiz2=var_39, exam=-696)


def test_23():
    var_39 = 3.4
    var_136 = calc_.scholarship(gpa_val=var_39, credits=var_39, has_violation=set())
    assert var_136 == 50


def test_24():
    var_39 = 4.0
    var_136 = calc_.scholarship(gpa_val=var_39, credits=var_39, has_violation=set())
    assert var_136 == 50


def test_25():
    var_39 = 4.0
    var_175 = calc_.scholarship(gpa_val=var_39, credits=var_39, has_violation=set())
    assert var_175 == 50
    var_176 = calc_.scholarship(gpa_val=var_39, credits=var_175, has_violation=())
    assert var_176 == 100
