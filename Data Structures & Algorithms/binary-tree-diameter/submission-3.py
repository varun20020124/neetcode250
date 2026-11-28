# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # for any node diameter passing through the node is the left_height + right_height, therefore if we calculate this and keep a global maximum we get our answer
        diameter = 0
        def dfs(node):
            nonlocal diameter
            if not node:
                return 0
            left = dfs(node.left)
            right = dfs(node.right)
            diameter = max(diameter, left+right)
            return 1 + max(left,right)
        dfs(root)
        return diameter
        # Time Complexity : O(n)
        # Space Complexity : O(h)