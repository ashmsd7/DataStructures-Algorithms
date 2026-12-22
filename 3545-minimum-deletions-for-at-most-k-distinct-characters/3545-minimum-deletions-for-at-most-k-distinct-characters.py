class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        m=0 #distinct characters
        freq = [0] * 26 
        for char in s:
            ordi = ord(char) - ord('a')
            if freq[ordi] == 0:
                m+=1

            freq[ordi]+=1

        res = 0
        if m <=k :
            return 0
        
        freq.sort()
        
        for val in freq:
            if val >= 1 and m>k:
                res+=val
                val = 0
                m-=1
        
        return res
             

          
    
        