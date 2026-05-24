"""
Project Euler - Problem 1: Multiples of 3 or 5
===============================================

Problem Statement
-----------------
If we list all the natural numbers below 10 that are multiples of 3 or 5,
we get 3, 5, 6 and 9. The sum of these multiples is 23.

Find the sum of all the multiples of 3 or 5 below 1000.

Approach: Iterative
-------------------
Iterate through all natural numbers from 1 up to (but not including) 1000
and accumulate those divisible by 3 or 5 using the modulo operator (%).

Time Complexity:  O(N) where N = 1000
Space Complexity: O(1)
"""

def solve_multiples(limit: int = 1000) -> int:
    """Return the sum of all natural numbers below *limit* that are multiples of 3 or 5.

    Args:
        limit: The exclusive upper bound to check (default 1000).

    Returns:
        The sum of all qualifying multiples.

    Examples:
        >>> solve_multiples(10)
        23
        >>> solve_multiples(1000)
        233168
    """
    total_sum = 0
    for i in range(1, limit):
        if i % 3 == 0 or i % 5 == 0:
            total_sum += i
    return total_sum

if __name__ == "__main__":
    answer = solve_multiples()
    print(f"Sum of all multiples of 3 or 5 below 1000: {answer}")