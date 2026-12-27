class Solution:
    def validSquare(self, p1: list[int], p2: list[int], p3: list[int], p4: list[int]) -> bool:
        x1 , y1 = p1
        x2 , y2 = p2
        x3 , y3 = p3
        x4 , y4 = p4

        if any ([p1 == p2 , p2 == p3 , p3 == p4 , p4 == p1 , p1 == p3 , p2 == p4]):
            return False
        
        p1p2 = (x2-x1)**2 + (y2-y1)**2
        p2p3 = (x3-x2)**2 + (y3-y2)**2
        p3p4 = (x4-x3)**2 + (y4-y3)**2
        p4p1 = (x1-x4)**2 + (y1-y4)**2

        diag1 = (x1-x3)**2 + (y1-y3)**2
        diag2 = (x2-x4)**2 + (y2-y4)**2
 
        Setter = set()
        Setter.add(p1p2)
        Setter.add(p2p3)
        Setter.add(p3p4)
        Setter.add(p4p1)
        Setter.add(diag1)
        Setter.add(diag2)

        if len(Setter) == 2:
            return True
        
        return False

