# Division by zero is a runtime error.
# expect ast: (/ 1 0)
# expect check: OK
# expect static: RUNTIME ERROR
# expect dynamic: RUNTIME ERROR
1 / 0
