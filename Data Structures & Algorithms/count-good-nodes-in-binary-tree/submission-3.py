# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        goodNodes = 0

        def dfs(root, maxValue):
            nonlocal goodNodes
            if not root:
                return

            if root.val >= maxValue:
                goodNodes += 1
                maxValue = root.val

            dfs(root.left, maxValue)
            dfs(root.right, maxValue)

        dfs(root, root.val)
        return goodNodes