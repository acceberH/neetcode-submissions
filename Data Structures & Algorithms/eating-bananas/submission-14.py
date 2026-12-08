class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        while left<right:
            time = 0

            mid = (left+right)//2

            for pile in piles:
                time += math.ceil(pile/mid)
            if time <= h:
                right = mid
            else:
                left = mid+1
        return left


