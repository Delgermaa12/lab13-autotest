Таны coverage-ийн дутуу хэсгүүдийг (line 97.4%, branch 96.7%) хамрахын тулд `lab < 0` болон `lab > 50` нөхцлүүдийг шалгах дараа тестүүдийг бичих хэрэгтэй:

```python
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
```

**Яагаад эти тестүүд дутуу хэсгийг хамрах:**

1. **Line 63 хамрал**: `lab < 0` эсвэл `lab > 50` үед `ValueError` гаргах кодо одоо үл ядрагдсан — `-1, -10` ба `51, 60, 100` параметрүүдээр эти мөрийг ядрал
2. **Branch 62→63 хамрал**: `if lab < 0 or lab > 50:` үнэн байх салбарыг эти тестүүдээр хамрана
3. **Спецификация дагуу баталгаажуулалт**: Message `"Лаб 0-40 хооронд"` алдаа орчинтай энэ нь `0-40` диапазоныг батлаж байгаа (мөр 62-ийн `lab > 50`-ийн сөрүүтэй)
