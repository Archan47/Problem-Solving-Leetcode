# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def hasPathSum(self, root, targetSum):
        """
        :type root: Optional[TreeNode]
        :type targetSum: int
        :rtype: bool
        """
        if root is None:
            return False

        updatedSum = targetSum - root.val

        if root.left is None and root.right is None:
            return updatedSum == 0
        left = self.hasPathSum(root.left, updatedSum)
        right = self.hasPathSum(root.right, updatedSum)

        return left or right
