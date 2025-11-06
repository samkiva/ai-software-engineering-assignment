"""Simple script to capture output without unicode issues"""
import sys
import io

# Set UTF-8 encoding for output
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Import and run the comparison
from code_comparison import run_comparison

if __name__ == "__main__":
    run_comparison()
