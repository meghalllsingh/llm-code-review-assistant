import ast

def analyze_python_code(code):

    try:
        tree = ast.parse(code)

        functions = sum(
            isinstance(node, ast.FunctionDef)
            for node in ast.walk(tree)
        )

        classes = sum(
            isinstance(node, ast.ClassDef)
            for node in ast.walk(tree)
        )

        imports = sum(
            isinstance(node, (ast.Import, ast.ImportFrom))
            for node in ast.walk(tree)
        )

        lines = len(code.splitlines())

        return {
            "lines": lines,
            "functions": functions,
            "classes": classes,
            "imports": imports
        }

    except Exception:
        return {
            "lines": len(code.splitlines()),
            "functions": 0,
            "classes": 0,
            "imports": 0
        }