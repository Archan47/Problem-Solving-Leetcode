# The isBadVersion API is already defined for you.
# @param version, an integer
# @return a bool
# def isBadVersion(version):

class Solution(object):
    def firstBadVersion(self, n):
        """
        :type n: int 
        :rtype: int
        """
        count = 0
        l = 1
        r = n
        while l < r:
            x = (l+r) // 2
            if isBadVersion(x):
                r = x
            else:
                l = x + 1
        return l

        