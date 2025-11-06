"""
Task 1: AI-Powered Code Completion Comparison
Comparing AI-suggested vs Manual implementation for dictionary sorting
"""

# ============================================
# VERSION 1: AI-Suggested Code (GitHub Copilot style)
# ============================================

def sort_dicts_ai(data_list, key_name, reverse=False):
    """
    Sort a list of dictionaries by a specific key using AI-suggested approach.
    
    Args:
        data_list: List of dictionaries to sort
        key_name: The key to sort by
        reverse: Sort in descending order if True
    
    Returns:
        Sorted list of dictionaries
    """
    return sorted(data_list, key=lambda x: x.get(key_name, 0), reverse=reverse)


# ============================================
# VERSION 2: Manual Implementation with Error Handling
# ============================================

def sort_dicts_manual(data_list, key_name, reverse=False, default_value=None):
    """
    Sort a list of dictionaries by a specific key with comprehensive error handling.
    
    Args:
        data_list: List of dictionaries to sort
        key_name: The key to sort by
        reverse: Sort in descending order if True
        default_value: Value to use for missing keys
    
    Returns:
        Sorted list of dictionaries
    
    Raises:
        ValueError: If input is invalid
    """
    # Input validation
    if not isinstance(data_list, list):
        raise ValueError("Input must be a list")
    
    if not data_list:
        return []
    
    # Check if all items are dictionaries
    if not all(isinstance(item, dict) for item in data_list):
        raise ValueError("All items must be dictionaries")
    
    # Determine default value if not provided
    if default_value is None:
        # Find the first occurrence of the key to determine type
        sample_value = None
        for item in data_list:
            if key_name in item:
                sample_value = item[key_name]
                break
        
        # Set appropriate default based on type
        if sample_value is None:
            default_value = 0
        elif isinstance(sample_value, (int, float)):
            default_value = float('-inf') if reverse else float('inf')
        elif isinstance(sample_value, str):
            default_value = ''
        else:
            default_value = None
    
    # Sort with custom key function
    try:
        return sorted(
            data_list,
            key=lambda x: x.get(key_name, default_value),
            reverse=reverse
        )
    except TypeError as e:
        raise ValueError(f"Cannot compare values for key '{key_name}': {e}")


# ============================================
# TESTING AND COMPARISON
# ============================================

def run_comparison():
    """Test both implementations with various scenarios."""
    import time
    
    # Test data
    test_cases = [
        {
            "name": "Basic sorting by age",
            "data": [
                {"name": "Alice", "age": 30},
                {"name": "Bob", "age": 25},
                {"name": "Charlie", "age": 35}
            ],
            "key": "age"
        },
        {
            "name": "Missing keys scenario",
            "data": [
                {"name": "Alice", "score": 95},
                {"name": "Bob"},  # Missing 'score'
                {"name": "Charlie", "score": 87}
            ],
            "key": "score"
        },
        {
            "name": "Large dataset (1000 items)",
            "data": [{"id": i, "value": i % 100} for i in range(1000)],
            "key": "value"
        }
    ]
    
    print("=" * 70)
    print("CODE COMPLETION COMPARISON: AI vs MANUAL")
    print("=" * 70)
    
    for test in test_cases:
        print(f"\n{test['name']}:")
        print("-" * 70)
        
        # Test AI version
        start_ai = time.perf_counter()
        try:
            result_ai = sort_dicts_ai(test['data'], test['key'])
            time_ai = (time.perf_counter() - start_ai) * 1000
            print(f"✓ AI Version: {time_ai:.4f}ms")
            if len(result_ai) <= 5:
                print(f"  Result: {result_ai}")
        except Exception as e:
            print(f"✗ AI Version Error: {e}")
        
        # Test Manual version
        start_manual = time.perf_counter()
        try:
            result_manual = sort_dicts_manual(test['data'], test['key'])
            time_manual = (time.perf_counter() - start_manual) * 1000
            print(f"✓ Manual Version: {time_manual:.4f}ms")
            if len(result_manual) <= 5:
                print(f"  Result: {result_manual}")
        except Exception as e:
            print(f"✗ Manual Version Error: {e}")
    
    # Performance comparison with large dataset
    print("\n" + "=" * 70)
    print("PERFORMANCE ANALYSIS (10,000 items)")
    print("=" * 70)
    
    large_data = [{"id": i, "value": i % 1000} for i in range(10000)]
    
    # AI version timing
    start = time.perf_counter()
    for _ in range(10):
        sort_dicts_ai(large_data, "value")
    ai_time = (time.perf_counter() - start) / 10 * 1000
    
    # Manual version timing
    start = time.perf_counter()
    for _ in range(10):
        sort_dicts_manual(large_data, "value")
    manual_time = (time.perf_counter() - start) / 10 * 1000
    
    print(f"AI Version Average: {ai_time:.2f}ms")
    print(f"Manual Version Average: {manual_time:.2f}ms")
    print(f"Difference: {abs(ai_time - manual_time):.2f}ms")
    
    print("\n" + "=" * 70)
    print("ANALYSIS SUMMARY")
    print("=" * 70)
    print("""
AI-Suggested Version:
✓ Pros: Concise (3 lines), fast to write, suitable for most cases
✗ Cons: Lacks validation, silent failures, no error messages

Manual Implementation:
✓ Pros: Comprehensive error handling, type-aware, production-ready
✗ Cons: More code (40+ lines), slightly slower due to validation

VERDICT:
- Rapid prototyping: AI version wins
- Production systems: Manual version wins
- Optimal approach: Use AI for scaffolding, then add manual refinements
    """)


if __name__ == "__main__":
    run_comparison()
