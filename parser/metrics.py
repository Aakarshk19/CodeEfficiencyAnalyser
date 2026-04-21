def detect_recursion(function_names, calls):
    return any(func in calls for func in function_names)


def count_lines(code: str):
    lines = code.split("\n")
    return sum(
        1 for line in lines
        if line.strip() and not line.strip().startswith("#")
    )