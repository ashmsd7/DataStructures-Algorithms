class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        #ABAB -> K =2 => AAAA OR BBBB ans = 4
        freq = [0]*26

        #AABBBBAAAABB  K = 3, l = 0 , r = 0 at every r movemenet we will check the max(frequency) .. max > k -> A

        #AABCBBC K = 3 , 

        n = len(s)
        l = 0 
        max_len = 0

        for r in range(n):
            idx = ord(s[r]) - ord('A')
            freq[idx]+=1
            if (r-l+1) - max(freq) > k:
                l_idx = ord(s[l]) - ord('A')
                freq[l_idx]-=1
                l+=1
            else:
                max_len = max(max_len,r-l+1)
            
        return max_len
        #AAABCD , K = 2 


            

        

        