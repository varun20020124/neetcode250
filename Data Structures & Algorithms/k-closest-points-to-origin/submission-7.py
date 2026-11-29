class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        maxheap = []
        for x,y in points:
            heapq.heappush(maxheap, ((x**2 + y**2), x,y))
        result = []
        for _ in range(k):
            dist, x,y = heapq.heappop(maxheap)
            result.append([x,y])
        return result