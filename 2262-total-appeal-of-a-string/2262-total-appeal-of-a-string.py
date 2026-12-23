class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        res = 0
        last_repeated = {}

        for i , ch in enumerate(s):
            prev = last_repeated.get(ch,-1)

            res+= (i - prev) * (n - i)
            last_repeated[ch] = i
        
        return res


        