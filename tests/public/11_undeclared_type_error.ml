# An undeclared variable is a type error.
# expect ast: (+ x 1)
# expect check: TYPE ERROR
# expect static: TYPE ERROR
# expect dynamic: TYPE ERROR
x + 1
