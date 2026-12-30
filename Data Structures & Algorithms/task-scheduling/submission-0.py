class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        heap = []
        count = Counter(tasks)
        for freq in count.values():
            heapq.heappush(heap, -freq)
        queue = deque()
        t = 0
        while heap or queue:
            t +=1
            if queue and queue[0][1] <= t:
                freq, readyTime = queue.popleft()
                heapq.heappush(heap, freq)
            if heap:
                freq = heapq.heappop(heap)
                freq+=1
                if freq!=0:
                    queue.append((freq, t+n+1))
        return t