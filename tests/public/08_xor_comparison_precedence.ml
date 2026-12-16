# Comparison binds tighter than xor, and xor binds tighter than or.
# expect ast: (or (xor true (<= (+ 1 2) 3)) (and false true))
# expect check: OK
# expect static: false
# expect dynamic: false
true xor 1 + 2 <= 3 or false and true
