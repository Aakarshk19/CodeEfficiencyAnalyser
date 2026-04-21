from parser.extractor import extract_features


def test_simple_code():
    code = "for i in range(5): print(i)"
    result = extract_features(code)

    assert result["num_loops"] == 1
    assert result["nested_depth"] == 1


def test_recursion():
    code = """
def f(n):
    if n == 0:
        return 1
    return f(n-1)
"""
    result = extract_features(code)

    assert result["has_recursion"] is True