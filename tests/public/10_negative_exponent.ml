# A negative exponent is a runtime error.
# expect ast: (^ 2 (- 0 1))
# expect check: OK
# expect static: RUNTIME ERROR
# expect dynamic: RUNTIME ERROR
2 ^ (0 - 1)
