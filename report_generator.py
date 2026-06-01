def generate_report(metrics, score_data, review):

    report = f"""
# Code Review Report

## Code Metrics

- Lines: {metrics['lines']}
- Functions: {metrics['functions']}
- Classes: {metrics['classes']}
- Imports: {metrics['imports']}

## Quality Assessment

- Quality Score: {score_data['quality_score']}/10
- Complexity: {score_data['complexity']}

## AI Review

{review}
"""

    return report