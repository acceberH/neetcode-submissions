class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        n = len(nums)
        seen = set(nums)
        ans = 0
        for num in seen:
            if num-1 not in seen:
                start = num
                length = 1
                while start+1 in seen:
                    length+=1
                    start+=1
                ans = max(ans,length)
        return ans
