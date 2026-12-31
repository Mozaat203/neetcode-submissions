# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        result = []
        def dfs(root, depth):
            if not root:
                return

            if len(result) == depth:
                result.append([])

            result[depth].append(root.val)
            dfs(root.left, depth+1)
            dfs(root.right, depth+1)

            return result

        dfs(root, 0)
        new_result = []
        for i in range(len(result)):
            new_result.append(result[i][-1])

        return new_result