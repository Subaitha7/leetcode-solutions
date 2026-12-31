
"""
Problem: Fibonacci Number
LeetCode: 509
Difficulty: Easy
Topic: Dynamic Programming

Approaches:

1. Memoization (Top-Down DP)
   - Time Complexity: O(n)
   - Space Complexity: O(n) + O(n) = O(n)
       - DP array: O(n)
       - Recursion stack: O(n)

2. Tabulation (Bottom-Up DP)
   - Time Complexity: O(n)
   - Space Complexity: O(n)
       - DP array: O(n)
       - No recursion stack

3. Tabulation with Space Optimization
   - Time Complexity: O(n)
   - Space Complexity: O(1)
       - Only two previous values are maintained.
"""

class Solution:

    # 1. Memoization (Top-Down DP)
    def fib_memoization(self, n: int) -> int:
        dp = [-1] * (n + 1)

        def fn(n):
            if n <= 1:
                return n

            if dp[n] != -1:
                return dp[n]

            dp[n] = fn(n - 1) + fn(n - 2)
            return dp[n]

        return fn(n)

    # 2. Tabulation (Bottom-Up DP)
    def fib_tabulation(self, n: int) -> int:
        if n <= 1:
            return n

        dp = [-1] * (n + 1)
        dp[0] = 0
        dp[1] = 1

        for i in range(2, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]

        return dp[n]

    # 3. Tabulation with Space Optimization
    def fib_space_optimized(self, n: int) -> int:
        if n <= 1:
            return n

        prev2 = 0
        prev = 1

        for i in range(2, n + 1):
            cur_i = prev2 + prev
            prev2 = prev
            prev = cur_i

        return prev

