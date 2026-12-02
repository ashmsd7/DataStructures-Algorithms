class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        res = []
        hasher = {}
        for i in range(len(strs)):
            stringer = strs[i]
            sort_str = ''.join(sorted(stringer))
            if sort_str not in hasher:
                hasher[sort_str] = []
            hasher[sort_str].append(stringer)
        
        for key,val in hasher.items():
            res.append(val)
        
        return res





        