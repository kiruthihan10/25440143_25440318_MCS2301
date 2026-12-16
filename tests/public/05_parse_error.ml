# Missing 'in' after the let binding
# expect ast: PARSE ERROR at 6:11
# expect check: PARSE ERROR at 6:11
# expect static: PARSE ERROR at 6:11
# expect dynamic: PARSE ERROR at 6:11
let x = 3 x + 1
