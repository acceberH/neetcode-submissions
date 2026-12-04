class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #[-4,-1,-1,0,1,2]
        #  0  1  2 3 4 5
        n = len(nums)
        ans = []
        nums.sort()
        for i in range(n):
            j = i+1 #4
            k = n-1 #4
            if i > 0 and nums[i]==nums[i-1]:
                continue
            while j<k:
                res = nums[i]+nums[j]+nums[k] #-1-0+1 = 0
                if res<0:
                    j+=1
                elif res>0:
                    k-=1
                else:
                    ans.append([nums[i],nums[j],nums[k]])#[-1,-1,2],[-1,0,1]
                    j+=1 
                    k-=1
                    while j<k and nums[j]==nums[j-1]:
                        j+=1
                    while j<k and nums[k]==nums[k+1]:
                        k-=1
        return ans
