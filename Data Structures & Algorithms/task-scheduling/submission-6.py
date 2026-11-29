class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)
        maxheap = []
        for key, val in count.items():
            heapq.heappush(maxheap, (-val,key))
        q = deque()
        time = 0
        while maxheap or q:
            time+=1
            if maxheap:
                freq, task = heapq.heappop(maxheap)
                freq+=1
                if freq < 0:
                    q.append((time+n, freq, task))
            if q and q[0][0] == time:
                _,freq,task = q.popleft()
                heapq.heappush(maxheap, (freq,task))
        return time
