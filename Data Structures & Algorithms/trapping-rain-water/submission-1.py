class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, len(height)-1
        water = 0
        leftMax, rightMax = height[l], height[r]
        while l<r:
            if height[l] <= height[r]:
                l+=1
                water += max(leftMax - height[l], 0)

                leftMax = max(leftMax, height[l])
            else:
                r-=1
                water += max(rightMax - height[r], 0)
                
                rightMax = max(rightMax, height[r])
        return water
            


            



                
