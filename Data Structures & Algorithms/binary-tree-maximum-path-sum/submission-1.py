# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        global_max = float('-inf')
        def dfs(root):
            nonlocal global_max

            if not root:
                return 0

            left_gain = max(dfs(root.left),0)
            right_gain = max(dfs(root.right), 0)

            global_max = max(global_max, left_gain+right_gain+root.val)
            
            return root.val + max(left_gain, right_gain)

        dfs(root)
        return global_max