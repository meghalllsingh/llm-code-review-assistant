def detect_language(code):

    code = code.lower()

    if "#include" in code:
        return "C++"

    elif "public static void main" in code:
        return "Java"

    elif "console.log" in code:
        return "JavaScript"

    elif "def " in code:
        return "Python"

    else:
        return "Unknown"