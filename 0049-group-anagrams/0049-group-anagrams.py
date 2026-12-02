class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        #eat -> e:1, a:1,t:1 ate -> e:1,a:1,t:1 [1,0,0,0,1...1]

        hasher = {}
        for word in strs:
            char_array = [0]*26
            for char in word:
                char_array[ord(char) - ord('a')]+=1
            

            key = tuple(char_array)
            if key not in hasher:
                hasher[key] = []
            
            hasher[key].append(word)
        
        return list(hasher.values())

            










        