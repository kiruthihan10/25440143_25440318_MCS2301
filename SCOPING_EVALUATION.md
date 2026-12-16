# Static and Dynamic Scope Evaluation

MiniLang type checking is independent of runtime scope. Both programs below type-check as `int` in the standard scope-independent environment, while static and dynamic execution produce different values.

## Program 1: `13_shadowed_parameter.ml`

Source:

```ml
let base = 5 in
let fun add_base(n) = n + base in
let fun invoke(base) = add_base(3) in
invoke(100)
```

AST:

```text
(let base 5 (fun add_base n (+ n base) (fun invoke base (call add_base 3) (call invoke 100))))
```

Type result: `int`, from `check`; `invoke(100)` returns an integer in both scope modes.

- Static environment captured by `add_base`: the definition environment contains `base -> 5`, `n -> int`, and the parameter is bound to `3` at call time. The function therefore evaluates `3 + 5`.
- Dynamic call-site environment: the call to `add_base(3)` occurs while `invoke` is executing, so dynamic lookup sees `invoke`'s parameter `base -> 100`. The function therefore evaluates `3 + 100`.
- Static runtime result: `8`
- Dynamic runtime result: `103`

## Program 2: `14_caller_factor.ml`

Source:

```ml
let factor = 2 in
let fun scale(n) = n * factor in
let fun run(factor) = scale(4) in
run(10)
```

AST:

```text
(let factor 2 (fun scale n (* n factor) (fun run factor (call scale 4) (call run 10))))
```

Type result: `int`, from `check`; the call chain returns an integer in both scope modes.

- Static environment captured by `scale`: its definition environment contains `factor -> 2`, and `n -> int`; the argument `4` is then added to the call environment. The function evaluates `4 * 2`.
- Dynamic call-site environment: `scale(4)` is called from `run`, whose parameter is `factor -> 10`. Dynamic lookup finds that binding for `factor`, so the function evaluates `4 * 10`.
- Static runtime result: `8`
- Dynamic runtime result: `40`
