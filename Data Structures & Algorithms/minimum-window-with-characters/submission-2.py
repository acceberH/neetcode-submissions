class Solution:
    def minWindow(self, s: str, t: str) -> str:
        countt = {}
        counts = {}
        left = 0
        min_len = float("inf")
        ans = ""

        for char in t:
            if char not in countt:
                countt[char] = 1
            else:
                countt[char] += 1

        have = 0
        need = len(countt)

        for right in range(len(s)):
            char = s[right]

            if char not in counts:
                counts[char] = 1
            else:
                counts[char] += 1

            # 当前字符刚好满足频率要求
            if char in countt and counts[char] == countt[char]:
                have += 1

            while have == need:

                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    ans = s[left:right + 1]
                counts[s[left]] -= 1
                if s[left] in countt and counts[s[left]] < countt[s[left]]:
                    have -= 1

                left += 1

        return ans