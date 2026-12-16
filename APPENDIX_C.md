# Appendix C: Test Execution Evidence

The commands below were run on 2026-12-16 using the Windows `py` launcher.

## Complete test suite

Command:

```text
py run_tests.py
```

Captured terminal output:

```text
PASS tests\public\01_arithmetic.ml [ast]
PASS tests\public\01_arithmetic.ml [check]
PASS tests\public\01_arithmetic.ml [static]
PASS tests\public\01_arithmetic.ml [dynamic]
PASS tests\public\02_let_if.ml [ast]
PASS tests\public\02_let_if.ml [check]
PASS tests\public\02_let_if.ml [static]
PASS tests\public\02_let_if.ml [dynamic]
PASS tests\public\03_scoping.ml [ast]
PASS tests\public\03_scoping.ml [check]
PASS tests\public\03_scoping.ml [static]
PASS tests\public\03_scoping.ml [dynamic]
PASS tests\public\04_type_error.ml [ast]
PASS tests\public\04_type_error.ml [check]
PASS tests\public\04_type_error.ml [static]
PASS tests\public\04_type_error.ml [dynamic]
PASS tests\public\05_parse_error.ml [ast]
PASS tests\public\05_parse_error.ml [check]
PASS tests\public\05_parse_error.ml [static]
PASS tests\public\05_parse_error.ml [dynamic]
PASS tests\public\06_nested_scoping.ml [ast]
PASS tests\public\06_nested_scoping.ml [check]
PASS tests\public\06_nested_scoping.ml [static]
PASS tests\public\06_nested_scoping.ml [dynamic]
PASS tests\public\07_left_associative_power.ml [ast]
PASS tests\public\07_left_associative_power.ml [check]
PASS tests\public\07_left_associative_power.ml [static]
PASS tests\public\07_left_associative_power.ml [dynamic]
PASS tests\public\08_xor_comparison_precedence.ml [ast]
PASS tests\public\08_xor_comparison_precedence.ml [check]
PASS tests\public\08_xor_comparison_precedence.ml [static]
PASS tests\public\08_xor_comparison_precedence.ml [dynamic]
PASS tests\public\09_division_by_zero.ml [ast]
PASS tests\public\09_division_by_zero.ml [check]
PASS tests\public\09_division_by_zero.ml [static]
PASS tests\public\09_division_by_zero.ml [dynamic]
PASS tests\public\10_negative_exponent.ml [ast]
PASS tests\public\10_negative_exponent.ml [check]
PASS tests\public\10_negative_exponent.ml [static]
PASS tests\public\10_negative_exponent.ml [dynamic]
PASS tests\public\11_undeclared_type_error.ml [ast]
PASS tests\public\11_undeclared_type_error.ml [check]
PASS tests\public\11_undeclared_type_error.ml [static]
PASS tests\public\11_undeclared_type_error.ml [dynamic]
PASS tests\public\12_missing_function_parenthesis.ml [ast]
PASS tests\public\12_missing_function_parenthesis.ml [check]
PASS tests\public\12_missing_function_parenthesis.ml [static]
PASS tests\public\12_missing_function_parenthesis.ml [dynamic]
PASS tests\public\13_shadowed_parameter.ml [ast]
PASS tests\public\13_shadowed_parameter.ml [check]
PASS tests\public\13_shadowed_parameter.ml [static]
PASS tests\public\13_shadowed_parameter.ml [dynamic]
PASS tests\public\14_caller_factor.ml [ast]
PASS tests\public\14_caller_factor.ml [check]
PASS tests\public\14_caller_factor.ml [static]
PASS tests\public\14_caller_factor.ml [dynamic]

56/56 passed
results written to results.txt
```

## Public and group test directories

Command:

```text
py run_tests.py tests/public tests
```

Captured summary output:

```text
112/112 passed
results written to results.txt
```

The command ran the public directory and the complete `tests` directory. Because `tests/public` is nested under `tests`, the public files were included twice. The complete 112-line PASS transcript and per-expectation commands are recorded in [results.txt](results.txt).

## Direct output checks

The following CLI calls verify single-line `ast`, `check`, and scope behavior.

```text
$ py minilang.py ast tests/public/13_shadowed_parameter.ml
(let base 5 (fun add_base n (+ n base) (fun invoke base (call add_base 3) (call invoke 100))))

$ py minilang.py check tests/public/13_shadowed_parameter.ml
OK

$ py minilang.py run tests/public/13_shadowed_parameter.ml --scope=static
8

$ py minilang.py run tests/public/13_shadowed_parameter.ml --scope=dynamic
103

$ py minilang.py ast tests/public/04_type_error.ml
(if (< 1 2) 3 false)

$ py minilang.py check tests/public/04_type_error.ml
TYPE ERROR: if branches have mismatched types: int and bool
```
