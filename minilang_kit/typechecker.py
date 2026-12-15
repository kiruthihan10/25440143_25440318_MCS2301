"""Type checker for MiniLang expressions.

The environment `env` is the inherited attribute (variable name -> type);
the returned type is the synthesised attribute.
"""

from typing import Union

from .ast_nodes import (
    BinOp,
    Bool,
    Call,
    FunDef,
    If,
    Let,
    Max,
    Neg,
    Node,
    Not,
    Num,
    Var,
)
from .errors import TypeCheckError

INT, BOOL, FUN = "int", "bool", "int -> int"
ARITHMETIC_OPERATORS = {"+", "-", "*", "/", "%", "^"}
BOOLEAN_OPERATORS = {"and", "or", "xor"}
INTEGER_COMPARISON_OPERATORS = {"<", "<="}
EQUALITY_OPERATORS = {"==", "!="}


def type_of(node: Node, env: dict[str, str]) -> str:
    if isinstance(node, Num):
        return INT
    if isinstance(node, Bool):
        return BOOL
    if isinstance(node, Var):
        return node.get_type_from_env(env)
    if isinstance(node, Let):
        value_type = type_of(node.value, env)
        body_env = env.copy()
        body_env[node.name] = value_type
        return type_of(node.body, body_env)
    if isinstance(node, FunDef):
        """
        A function definition binds an integer parameter while checking the body.
        It does not bind the function name in the body because MiniLang functions
        are not recursive. The body must be an integer, and the function is
        available in the rest expression with type int -> int.
        """
        body_env = env.copy()
        body_env[node.param] = INT

        """
        Check the type of the body of the function should be an integer 
        """
        body_type = type_of(node.body, body_env)
        if body_type != INT:
            raise TypeCheckError(
                f"function '{node.name}' body has type {body_type}, expected int"
            )

        """
        Check the type of the rest of the expression should be an integer
        """
        rest_env = env.copy()
        rest_env[node.name] = FUN
        return type_of(node.rest, rest_env)

    if isinstance(node, Call):
        """
        Check if function name is declared in the environment and if it is a function type.
        Check if the argument type is an integer.
        """
        if node.name not in env:
            raise TypeCheckError(f"undeclared function '{node.name}'")

        function_type = env[node.name]
        if function_type != FUN:
            raise TypeCheckError(
                f"'{node.name}' is not a function, got {function_type}"
            )

        argument_type = type_of(node.arg, env)
        if argument_type != INT:
            raise TypeCheckError(
                f"function '{node.name}' requires int argument, got {argument_type}"
            )
        return INT

    if isinstance(node, Neg):
        """
        Check if the expression inside the unary minus is an integer.
        """
        if type_of(node.expr, env) != INT:
            raise TypeCheckError("unary minus requires an integer")
        return INT

    if isinstance(node, Max):
        """
        Check if the left and right expressions of the max operator are integers.
        """
        if type_of(node.left, env) != INT or type_of(node.right, env) != INT:
            raise TypeCheckError("max requires integers")
        return INT

    if isinstance(node, Not):
        """
        Check if the expression inside the 'not' operator is a boolean.
        """
        expr_type = type_of(node.expr, env)
        if expr_type != BOOL:
            raise TypeCheckError(
                f"operator 'not' requires bool operand, got {expr_type}"
            )
        return BOOL

    if isinstance(node, If):
        """
        Check if the condition of the if expression is a boolean, and if the then and else branches have the same type.
        """
        cond_type = type_of(node.cond, env)
        if cond_type != BOOL:
            raise TypeCheckError(f"if test requires bool, got {cond_type}")
        then_type = type_of(node.then_branch, env)
        else_type = type_of(node.else_branch, env)
        if then_type != else_type:
            raise TypeCheckError(
                f"if branches have mismatched types: {then_type} and {else_type}"
            )
        return then_type

    if isinstance(node, BinOp):
        supported_operators = (
            ARITHMETIC_OPERATORS
            | BOOLEAN_OPERATORS
            | INTEGER_COMPARISON_OPERATORS
            | EQUALITY_OPERATORS
        )
        if node.op not in supported_operators:
            raise TypeCheckError(f"unsupported operator '{node.op}'")

        left_type = type_of(node.left, env)
        right_type = type_of(node.right, env)

        def check_types(
            expected_type: str, expected_type_format_str: str
        ) -> Union[str, None]:
            if left_type != expected_type or right_type != expected_type:
                return (
                    f"operator '{node.op}' requires {expected_type_format_str} "
                    f"operands, got {left_type} and {right_type}"
                )
            return None

        if node.op in BOOLEAN_OPERATORS:
            error_message = check_types(BOOL, "bool")
            if error_message:
                raise TypeCheckError(error_message)
            return BOOL

        if node.op in INTEGER_COMPARISON_OPERATORS:
            error_message = check_types(INT, "int")
            if error_message:
                raise TypeCheckError(error_message)
            return BOOL

        if node.op in EQUALITY_OPERATORS:
            valid_types = (left_type == INT and right_type == INT) or (
                left_type == BOOL and right_type == BOOL
            )
            if not valid_types:
                raise TypeCheckError(
                    f"operator '{node.op}' requires int or bool operands, "
                    f"got {left_type} and {right_type}"
                )
            return BOOL

        error_message = check_types(INT, "int")
        if error_message:
            raise TypeCheckError(error_message)
        return INT

    raise TypeCheckError(f"unsupported expression '{type(node).__name__}'")


def check(node: Node) -> str:
    return type_of(node, {})
