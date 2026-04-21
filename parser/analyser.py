import ast

class CodeAnalyzer(ast.NodeVisitor):
    def __init__(self):
        self.num_loops = 0
        self.current_loop_depth = 0
        self.max_loop_depth = 0
        self.num_functions = 0
        self.function_names = set()
        self.calls = []

    def visit_For(self, node):
        self.num_loops += 1
        self.current_loop_depth += 1
        self.max_loop_depth = max(self.max_loop_depth, self.current_loop_depth)

        self.generic_visit(node)
        self.current_loop_depth -= 1

    def visit_While(self, node):
        self.num_loops += 1
        self.current_loop_depth += 1
        self.max_loop_depth = max(self.max_loop_depth, self.current_loop_depth)

        self.generic_visit(node)
        self.current_loop_depth -= 1

    def visit_FunctionDef(self, node):
        self.num_functions += 1
        self.function_names.add(node.name)

        self.generic_visit(node)

    def visit_Call(self, node):
        if isinstance(node.func, ast.Name):
            self.calls.append(node.func.id)

        self.generic_visit(node)