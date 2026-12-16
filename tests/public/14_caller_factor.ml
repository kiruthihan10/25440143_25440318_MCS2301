# A caller's local binding differs from the function's defining binding.
# expect ast: (let factor 2 (fun scale n (* n factor) (fun run factor (call scale 4) (call run 10))))
# expect check: OK
# expect static: 8
# expect dynamic: 40
let factor = 2 in
let fun scale(n) = n * factor in
let fun run(factor) = scale(4) in
run(10)
