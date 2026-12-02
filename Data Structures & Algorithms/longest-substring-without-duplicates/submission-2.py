class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        ans = 0
        left = 0
        #ans2 = 0
        for right in range(len(s)):
            cur = s[right]
            while cur in seen:
                seen.remove(s[left])
                left+=1
            seen.add(cur)
            length = right-left+1
            #ans2 = ans2+(right-left+1)
            if ans<length:
                ans = length
        return ans
        