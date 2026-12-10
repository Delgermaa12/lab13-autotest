#!/usr/bin/env bash
# Хэрэглээ: ./run_mutmut.sh tests_ai1   (tests_pynguin | tests_hypothesis | tests_ai1 | tests_ai2)
# Багц бүрийг calc.py-ийн мутантууд дээр тусад нь ажиллуулна.
set -e
suite="${1:?багцын хавтсаа өг}"
extra=""
# mutmut анхны код дээр бүх тест ногоон байхыг шаарддаг -> нуугдсан алдааг олдог 2 шинж чанарыг хасна
[ "$suite" = "tests_hypothesis" ] && extra="pytest_add_cli_args=-k not range_or_value_error and not single_field"
rm -rf mutants .hypothesis
cat > setup.cfg <<CFG
[mutmut]
source_paths=calc.py
also_copy=
    ${suite}/
    pytest.ini
pytest_add_cli_args_test_selection=${suite}/
${extra}
CFG
mutmut run
mutmut results --all true | awk '{print $NF}' | sort | uniq -c
rm -f setup.cfg
