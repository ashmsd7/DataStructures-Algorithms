class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq = Counter(bulbs)
        res = []
        for key,val in freq.items():
            if val%2!=0:
                res.append(key)
        
        res.sort()
        return res
                


        