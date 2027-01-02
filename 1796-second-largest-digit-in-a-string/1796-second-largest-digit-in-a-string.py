class Solution:
    def secondHighest(self, s: str) -> int:
        #can do with heap also but rather use something else like hashtable because of constraints

        #ok only 0-9 digits

        first = second = -1

        for c in s:
            if c.isdigit():
                c = int(c)
                if c > first:
                    first , second = c , first
                elif c < first and c > second:
                    second = c
            
        return second


        