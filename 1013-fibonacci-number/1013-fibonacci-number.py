class Solution:
    def fib(self, n: int) -> int:
        if n == 1 or n == 0:
            return n
        else:
            rem = self.fib(n-1) + self.fib(n-2)
        return rem

        