# Exponentiation is left-associative.
# expect ast: (^ (^ 2 3) 2)
# expect check: OK
# expect static: 64
# expect dynamic: 64
2 ^ 3 ^ 2
