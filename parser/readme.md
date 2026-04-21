Module: Parser (parser/)
Owner: Member A
Function: extract_features(code: str) -> dict

The parser module analyzes raw Python code using the ast and extracts structured features that represent code complexity and behavior.

These features are used by:

Dataset generation (Member B)
Rule engine (later stage)
ML model training

Output format:
{
  "num_loops": int,
  "nested_depth": int,
  "num_functions": int,
  "has_recursion": bool,
  "lines_of_code": int
}

num_loops: Total Number of loops (for+while)
nested_depth: Maximum depth of nested loops
num_functions: Total number of function definitions
has_recursion: Indicates whether any function calls itself
lines_ofCode: Total Lines of code