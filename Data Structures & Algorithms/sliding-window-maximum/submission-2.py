class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        ans = []
        left = 0
        q = deque()
        for right in range(len(nums)):
            while q and nums[q[-1]]<nums[right]:
                q.pop()
            q.append(right)
            if q[0]<left:
                q.popleft()
            if right-left+1 == k:
                ans.append(nums[q[0]])
                left+=1
        return ans








        # for right in range(len(nums)):
        #     if right - left + 1 == k:
        #         maxval = max(nums[left:right+1])
        #         ans.append(maxval)
        #         left+=1
        # return ans