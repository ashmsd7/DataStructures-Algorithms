class Solution:
    def resultingString(self, s: str) -> str:
        #stack concepts
        stacker = []
        for i in range(len(s)):
            if len(stacker) == 0:
                stacker.append(s[i])
                continue

            prev = stacker[-1]
            if abs(ord(s[i]) - ord(prev)) == 1 or abs(ord(s[i]) - ord(prev)) == 25:        
                stacker.pop()
            else:
                stacker.append(s[i])
    
        res = "".join(stacker)
        return res
    

        