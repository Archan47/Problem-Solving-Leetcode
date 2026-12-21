class Solution(object):
    def checkValid(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: bool
        """ 
        expected = set(list(range(1, len(matrix) + 1)))
        for vec in matrix:
            if set(vec) != expected:
                return False
        for col in range(len(matrix)):
            columnList = []
            for row in range(len(matrix)):
                columnList.append(matrix[row][col])
            columnSet = set(columnList)
            if columnSet != expected:
                return False
        return True

                    

