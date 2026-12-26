from heapq import heapify, heappop, heappush

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-weight for weight in stones]
        heapify(heap)

        while len(heap) >= 2:
            y = -heappop(heap)  
            x = -heappop(heap)  

            if y > x:
                heappush(heap, -(y - x))

        return -heap[0] if heap else 0