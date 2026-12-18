class Solution:
    def threeFibonacciSum(self, n: int) -> bool:
        def check(a, b, c):
            total = a + b + c
            if total == n:
                return True
            if total > n:
                return False
            return check(b, c, b + c)
        return check(0, 1, 1)