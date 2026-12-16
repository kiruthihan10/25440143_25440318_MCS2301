# A nested function call is affected by a caller parameter.
# expect ast: (let base 5 (fun add_base n (+ n base) (fun invoke base (call add_base 3) (call invoke 100))))
# expect check: OK
# expect static: 8
# expect dynamic: 103
let base = 5 in
let fun add_base(n) = n + base in
let fun invoke(base) = add_base(3) in
invoke(100)
