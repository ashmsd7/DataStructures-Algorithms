class Solution:
    def replaceDigits(self, s: str) -> str:
        def shift(c,x):
            return chr(ord(c) + int(x))

        n = len(s)
        result = ""
        for i in range(0,n,2):
            char = s[i]
            result+=char
            if i+1 < n:
                push = s[i+1]
                result+=shift(char,push)
                    
        return result
                    

            

        