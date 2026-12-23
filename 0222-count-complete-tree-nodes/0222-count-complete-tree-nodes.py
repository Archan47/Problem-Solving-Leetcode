# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def countNodes(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        if root is None:
            return 0
        left = self.leftHeight(root)
        right = self.rightHeight(root)
        if left == right:
             return (1 << left) - 1
        return 1 + (self.countNodes(root.left) + self.countNodes(root.right))

    def leftHeight(self,root):
        h = 0
        while root:
            h += 1
            root = root.left
        return h
    def rightHeight(self,root):
        h = 0
        while root:
            h += 1
            root = root.right
        return h         
