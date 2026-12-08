# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        res = root

        def dfs(node, p, q):
            nonlocal res
            if not node:
                return False

            if node == p or node == q:
                return node

            leftContains = dfs(node.left, p, q)
            rightContains = dfs(node.right, p, q)
            if leftContains and rightContains:
                res = node
                return False
            
            return leftContains or rightContains

        out = dfs(root, p, q)
        if out:
            return out
        return res