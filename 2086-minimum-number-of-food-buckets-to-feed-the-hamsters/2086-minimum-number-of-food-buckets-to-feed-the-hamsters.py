class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        
        if 'HHH' in hamsters:
            return -1
        
        if hamsters[0:2] == 'HH' or hamsters[n-2:] == 'HH':
            return -1
        
        if hamsters == 'H':
            return -1
        
        return hamsters.count('H') - hamsters.count('H.H')

        

        








        