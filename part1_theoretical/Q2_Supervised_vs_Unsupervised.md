# Q2: Compare supervised and unsupervised learning in automated bug detection

## Supervised Learning for Bug Detection

**Approach**: Requires labeled datasets containing examples of known bugs and clean code.

**Use Case**: Predicting whether new code contains specific bug types (e.g., null pointer exceptions, memory leaks, SQL injection vulnerabilities).

**Advantages**:
- High accuracy when training data is representative
- Can classify bug severity and type with precision
- Effective for detecting recurring, known bug patterns

**Limitations**: 
- Requires extensive labeled training data
- Only detects bug patterns present in training data
- Cannot identify novel or unprecedented bugs

## Unsupervised Learning for Bug Detection

**Approach**: Identifies anomalies and patterns without pre-labeled data.

**Use Case**: Detecting unusual code patterns, code smells, architectural inconsistencies, or deviations from normal coding practices.

**Advantages**:
- Can discover novel, previously unknown bug types
- No requirement for labeled datasets
- Adapts to evolving codebases naturally

**Limitations**:
- Higher false-positive rates requiring human verification
- Less precise in bug classification
- Difficulty distinguishing intentional unique code from bugs

## Comparison Summary

For automated bug detection in production, **supervised learning** excels at catching known, recurring bugs with high precision, making it suitable for CI/CD pipelines. **Unsupervised learning** is valuable for code quality analysis and discovering emerging issues. The optimal approach often combines both methods.

