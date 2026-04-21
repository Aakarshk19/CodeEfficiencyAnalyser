import ast
from .analyser import CodeAnalyzer
from .metrics import detect_recursion, count_lines
from .exceptions import InvalidCodeError


def extract_features(code: str) -> dict:
    if not code.strip():
        return {
            "num_loops": 0,
            "nested_depth": 0,
            "num_functions": 0,
            "has_recursion": False,
            "lines_of_code": 0
        }

    try:
        tree = ast.parse(code)
    except SyntaxError:
        raise InvalidCodeError("Invalid Python code")

    analyzer = CodeAnalyzer()
    analyzer.visit(tree)

    return {
        "num_loops": analyzer.num_loops,
        "nested_depth": analyzer.max_loop_depth,
        "num_functions": analyzer.num_functions,
        "has_recursion": detect_recursion(
            analyzer.function_names,
            analyzer.calls
        ),
        "lines_of_code": count_lines(code),
    }