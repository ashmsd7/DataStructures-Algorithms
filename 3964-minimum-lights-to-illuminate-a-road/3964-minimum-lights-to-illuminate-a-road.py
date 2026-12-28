class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        # illumination_array = [False] * n
        # for i in range(len(lights)):
        #     if lights[i]!=0:
        #         val = lights[i]
        #         idx_left = max(0,i-val)
        #         idx_right = min(n-1,i+val)
        #         illumination_array[idx_left:idx_right+1] = [True] * (idx_right - idx_left+1)
            
        
        # # for [0,0,0,0] -> we get [F , F , F , F]

        # # one light can handle 3Fs at max , but if it were [F,T,T,F] -> BUT THIS CASE is not possible , bcz if it were [0,0,1,0] -> [F,T,T,T] so every light will deal atleast 3 indices

        # #lets go with greedy approach only 

        # additional = 0
        # i = 0

        # while i<n:
        #     if illumination_array[i]:
        #         i+=1
        #         continue
        #     else:
        #         additional+=1
        #         i+=3
            
        
        # return additional


        #Welp brute force didnt work. Apparently optimal solution is to keep track of ranges which arent illuminated instead of repeatedly slicing like i did earlier, let me try using a while loop maybe?

        #[0,0,0,2,0]-> diff = [0,1,0,0,-1]

        n = len(lights)
        diff = [0]*(n+1)

        for i in range(n):
            if lights[i]!=0:
                val = lights[i]
                left = max(0,i-val)
                right = min(n-1,val+i)

                diff[left]+=1
                diff[right+1]-=1

        illumination = [False]*n
        active = 0

        for i in range(n):
            active+=diff[i]
            #basically we check if any bulb is illuminating block on this index
            illumination[i] = active > 0 #so every bulb within the 1 , -1 range would be true as they are being illuminated
        
        additional = 0
        i = 0

        while i < n:
            if illumination[i]:
                i+=1
            else:
                additional+=1
                i+=3 #this bulb will illuminate next light and previous light so need not process both indices 
        
        return additional





















        