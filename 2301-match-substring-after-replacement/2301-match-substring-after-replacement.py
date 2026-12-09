class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        # #fool3e7bar , sub = "leet"
        # l -> l , 3 -> e, or if 3 is in hash[s[e]] where s[e] -> [3] , e-> e, 7 is in hash[s[t]] , s[t] -> [7,8]. true
        
        hasher = {}
        for mapping in mappings:
            old , new = mapping
            if old not in hasher:
                hasher[old] = set()
            hasher[old].add(new)
        
        m = len(s)
        n = len(sub)

        for i in range(m - n + 1):
            valid = True
            for j in range(n):
                if s[i+j] == sub[j]:
                    continue
                if sub[j] not in hasher or s[i+j] not in hasher[sub[j]]:
                    valid = False
                    break
                
            if valid :
                return True
        
        return False
                



            

        

            