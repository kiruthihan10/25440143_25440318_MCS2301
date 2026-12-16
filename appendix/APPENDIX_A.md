# Appendix A: Attribute Grammar

## Notation

- `env` is the inherited type environment, mapping variable and function names to types.
- `env[x -> T]` denotes a copy of `env` with `x` bound to type `T`.
- The synthesized attribute of an expression `e` is its type, written `env |- e : T`.
- `int` denotes an integer, `bool` denotes a Boolean, and `int -> int` denotes a one-argument integer function.

| Production | Semantic rules |
|---|---|
| `program = expr ;` | `env = {}` is inherited by `expr`. The program has the synthesized type `T` if `{} |- expr : T`. |
| `expr = let_expr \| fun_expr \| if_expr \| or_expr ;` | Pass the inherited `env` to the selected alternative and synthesize the alternative's type. |
| `let_expr = "let" identifier "=" expr "in" expr ;` | For `let x = e1 in e2`, `env |- e1 : T1`; `env[x -> T1] |- e2 : T2`; synthesize `T2`. If `e1` or `e2` fails type checking, the type of the let expression is undefined and a type error is raised. |
| `fun_expr = "let" "fun" identifier "(" identifier ")" "=" expr "in" expr ;` | For `let fun f(p) = e in r`, check `env[p -> int] |- e : int`. The function name `f` is not available while checking `e`; recursive function calls are therefore not type-checked in the function body. Then check `env[f -> int -> int] |- r : T` and synthesize `T`. An integer return type is required for `e`; otherwise, raise a type error. |
| `if_expr = "if" expr "then" expr "else" expr ;` | `env |- c : bool`; `env |- t : T`; `env |- e : T`; synthesize `T`. Raise a type error if the condition is not Boolean or if the two branches have different types. |
| `or_expr = xor_expr { "or" xor_expr } ;` | Evaluate each operand under `env`. For a sequence `e1 or e2 or ...`, fold left with `BinOp("or", L, R)`. Each operand must have type `bool`; synthesize `bool`. |
| `xor_expr = and_expr { "xor" and_expr } ;` | Evaluate each operand under `env`. Fold left with `BinOp("xor", L, R)`. Each operand must have type `bool`; synthesize `bool`. |
| `and_expr = not_expr { "and" not_expr } ;` | Evaluate each operand under `env`. Fold left with `BinOp("and", L, R)`. Each operand must have type `bool`; synthesize `bool`. |
| `not_expr = "not" not_expr \| comparison_expr ;` | For `not e`, require `env |- e : bool` and synthesize `bool`. Otherwise pass the inherited `env` to `comparison_expr` and synthesize its type. |
| `comparison_expr = additive_expr [ ( "<" \| "==" \| "<=" \| "!=" ) additive_expr ] ;` | For `e1 op e2`, `op` is `<`, `<=`, `==`, or `!=`. Comparisons must be type-compatible: `<` and `<=` require two `int` operands; `==` and `!=` require both operands to have type `int` or both to have type `bool`. In every case synthesize `bool`. A comparison with no operator has the type of `e1`. A second comparison in the same expression is not accepted as another comparison operator. |
| `additive_expr = multiplicative_expr { ( "+" \| "-" ) multiplicative_expr } ;` | Fold left-associatively: `BinOp("+", L, R)` or `BinOp("-", L, R)`. `+` and `-` require `env |- L : int` and `env |- R : int`; synthesize `int`. |
| `multiplicative_expr = power_expr { ( "*" \| "/" ) power_expr } ;` | Fold left-associatively: `BinOp("*", L, R)` or `BinOp("/", L, R)`. Both operands must have type `int`; synthesize `int`. Division by zero is a runtime error, not a static type error. |
| `power_expr = factor { "^" factor } ;` | Fold left-associatively: `BinOp("^", L, R)`. Both operands must have type `int`; synthesize `int`. A negative exponent is a runtime error. |
| `factor = integer \| boolean \| identifier [ "(" expr ")" ] \| "(" expr ")" ;` | An integer or Boolean literal synthesizes `int` or `bool`; an identifier without arguments is a variable reference; a parenthesized expression inherits `env` and synthesizes the expression's type. |
| `factor = identifier "(" expr ")" ;` | For a call `f(a)`, require `env(f) = int -> int`, require `env |- a : int`, and synthesize `int`. An undeclared name or a name that is not a function is a type error. |
| `integer = digit { digit } ;` | Convert the token to a numeric value `n` and synthesize `int`. |
| `boolean = "true" \| "false" ;` | The literal has value `true` or `false` and synthesizes `bool`. |
| `identifier = letter { letter \| digit \| "_" } ;` | The identifier string `x` is inherited as the variable or function name. If `env(x) = T`, the identifier synthesizes `T`; otherwise raise `TYPE ERROR: undeclared variable 'x'`. |