# Appendix B: Big-Step Operational Semantics

## Notation

The evaluation judgment

```text
eval(expression, environment, scope) = value
```

means that `expression`, evaluated in `environment` under the selected `scope`, produces `value`.

- An environment is a finite map from names to runtime values, such as `{x -> 3, flag -> true}`.
- `env[x := value]` means a copy of `env` with `x` bound to `value`. This shadows any previous binding for `x`; it does not change `env`.
- `env[x]` means the value bound to `x`. Looking up a missing name is a runtime error.
- `scope` is either `static` or `dynamic`.
- Runtime values are integers, Booleans, and functions.
- A function value is written `function(parameter, body, definition_environment)`. In dynamic mode the definition environment is `none`.
- `copy(env)` means a shallow copy of the environment map, as in the interpreter.

Each inference rule below lists its premises above the line and its conclusion below the line. All expressions and environments in a rule use the same `scope`, unless the scope is shown explicitly.

## Integer and Boolean Values

```text
No premises
-------------------------------------
eval(integer n, env, scope) = n

No premises
-------------------------------------
eval(Boolean b, env, scope) = b
```

## Variable Lookup

```text
env[x] = value
-------------------------------------
eval(variable x, env, scope) = value
```

If `x` is absent from `env`, evaluation raises an unbound-variable runtime error.

## Let Expressions

For `let x = e1 in e2`:

```text
eval(e1, env, scope) = value1
eval(e2, env[x := value1], scope) = value2
-------------------------------------
eval(let x = e1 in e2, env, scope) = value2
```

The bound expression `e1` uses the original environment. The body `e2` uses a copy with the new binding. Thus, a `let` binding shadows an outer binding only within its body.

## Function Definitions

For `let fun f(p) = body in rest`, the interpreter first copies the current environment and creates a function value. It then binds the function name in the copied environment before evaluating `rest`.

Static scope:

```text
env_f = copy(env)
function_value = function(p, body, env_f)
env_f[f] = function_value
eval(rest, env_f, static) = result
-------------------------------------
eval(let fun f(p) = body in rest, env, static) = result
```

Dynamic scope:

```text
env_f = copy(env)
function_value = function(p, body, none)
env_f[f] = function_value
eval(rest, env_f, dynamic) = result
-------------------------------------
eval(let fun f(p) = body in rest, env, dynamic) = result
```

In static scope, the function captures `env_f`, and the interpreter adds the function's own binding to that same environment. This lets recursive calls find the function. In dynamic scope, no definition environment is captured; function-body lookups use the caller's environment instead.

## Conditionals

For `if condition then then_branch else else_branch`:

```text
eval(condition, env, scope) = true
eval(then_branch, env, scope) = result
-------------------------------------
eval(if condition then then_branch else else_branch, env, scope) = result
```

```text
eval(condition, env, scope) = false
eval(else_branch, env, scope) = result
-------------------------------------
eval(if condition then then_branch else else_branch, env, scope) = result
```

Only the selected branch is evaluated. The condition must produce a Boolean; otherwise, evaluation raises a runtime error.

## Function Application

For a call `f(argument)`, the function and argument are found/evaluated in the caller's environment. The parameter is then bound in a copy of the scope-selected environment before evaluating the function body.

Static scope:

```text
env[f] = function(p, body, definition_env)
eval(argument, env, static) = argument_value
eval(body, definition_env[p := argument_value], static) = result
-------------------------------------
eval(f(argument), env, static) = result
```

Dynamic scope:

```text
env[f] = function(p, body, none)
eval(argument, env, dynamic) = argument_value
eval(body, env[p := argument_value], dynamic) = result
-------------------------------------
eval(f(argument), env, dynamic) = result
```

In static scope, free variables in the function body are looked up in the definition environment. In dynamic scope, they are looked up in the caller environment. In both modes, the parameter binding is applied last and shadows a same-named binding. If `f` is missing, the interpreter raises an undefined-function error; if its value is not a function, it raises a runtime error.

## Example: Static Versus Dynamic Scope

```text
let base = 5 in
let fun add_base(n) = n + base in
let fun invoke(base) = add_base(3) in
invoke(100)
```

- Static scope: `add_base` uses its definition-time binding `base -> 5`; the result is `3 + 5 = 8`.
- Dynamic scope: `add_base` is called while `invoke` has `base -> 100`; the result is `3 + 100 = 103`.
