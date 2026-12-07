class Solution:
    def minWindow(self, s: str, t: str) -> str:
        #hash_t = {A:1.B:1,C:1}
        #hash_s = {A:1,B:1,C:1,D:1,E:1,O:1} how to compare?

        count = Counter(t)
        hash_t = dict(count)
        hash_ans = {}

        l, r = 0,0
        min_len = float('inf')
        best_l , best_r = 0 , 0

        while r < len(s):
            hash_ans[s[r]] = hash_ans.get(s[r],0) + 1
            while all(hash_ans.get(ch,0) >= count for ch , count in hash_t.items()):
                if r-l+1 < min_len:
                    best_l , best_r = l ,r
                    min_len = r - l + 1
                
                hash_ans[s[l]]-=1
                l+=1
            r+=1

        if min_len == float('inf'):
            return ""
            
        return s[best_l:best_r+1] 



        



        