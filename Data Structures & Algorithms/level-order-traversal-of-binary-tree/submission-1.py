# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root ==  None:
            return []
        q = deque()
        curLevel = 0
        levelCount = 1
        curLevelCount = 0
        nextLevelCount = 0
        result = []
        result.append([])
        q.append(root)
        while len(q) > 0:
            ele = q.popleft()
            result[curLevel].append(ele.val)
            curLevelCount += 1
            if ele.left:
                q.append(ele.left)
                nextLevelCount += 1
            if ele.right:
                q.append(ele.right)
                nextLevelCount += 1
            if curLevelCount == levelCount and nextLevelCount > 0:
                curLevel += 1
                curLevelCount = 0
                levelCount = nextLevelCount
                nextLevelCount = 0
                result.append([])
        return result
