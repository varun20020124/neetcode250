# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = 0
        q = deque()
        q.append((root,root.val))
        while q:
            node, max_node = q.popleft()
            if node.val >= max_node:
                count+=1
                max_node = node.val
            if node.left:
                q.append((node.left,max_node))
            if node.right:
                q.append((node.right,max_node))
        return count