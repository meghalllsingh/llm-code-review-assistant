def calculate_score(metrics):

    score = 10

    if metrics["lines"] > 200:
        score -= 2

    if metrics["functions"] > 10:
        score -= 1

    if metrics["imports"] > 15:
        score -= 1

    score = max(score, 1)

    if score >= 8:
        complexity = "Low"
    elif score >= 5:
        complexity = "Medium"
    else:
        complexity = "High"

    return {
        "quality_score": score,
        "complexity": complexity
    }