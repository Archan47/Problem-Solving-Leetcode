class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        res = []
        freq = Counter(arr)
        for item in arr:
            if freq[item] == 1:
                res.append(item)
        if len(res) < k:
            return ""
        return res[k-1]
        