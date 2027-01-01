class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        path = []
        ans = []
        curSum = 0
        def dfs(start, curSum):
            if curSum == target:
                ans.append(path[:])
                return
            if curSum > target:
                return

            for i in range(start, len(nums)):
                path.append(nums[i])
                dfs(i, curSum+nums[i])
                path.pop()
        dfs(0,0)
        return ans

            