# A nested call sees the caller's parameter only with dynamic scoping.
# expect ast: (let x 1 (fun add_x n (+ n x) (fun invoke x (call add_x 2) (call invoke 10))))
# expect check: OK
# expect static: 3
# expect dynamic: 12
let x = 1 in
let fun add_x(n) = n + x in
let fun invoke(x) = add_x(2) in
invoke(10)
