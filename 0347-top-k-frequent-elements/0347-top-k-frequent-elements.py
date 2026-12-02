import heapq
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        heaper = []
        freq = defaultdict(int)
        for num in nums:
            freq[num] = freq.get(num,0) + 1
        
        for key, value in freq.items():
            heapq.heappush(heaper,(-value,key))
        
        res = []
        while k:
            val=heapq.heappop(heaper)
            res.append(val[1])
            k-=1
        
        return res





        