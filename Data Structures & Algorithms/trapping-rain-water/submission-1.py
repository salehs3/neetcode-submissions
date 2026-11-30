class Solution:
    def trap(self, height: List[int]) -> int:
        i = 0
        j = len(height) - 1
        leftmax = 0
        rightmax = 0 
        total = 0

        while(i<j):
            if (height[i] < height[j]):
                if (leftmax <= height[i]):
                    leftmax = height[i]
                else:
                    total += leftmax - height[i]
                i+=1
            else:
                if (rightmax <= height[j]):
                    rightmax = height[j]
                else:
                    total += rightmax - height[j]
                j-=1
        return total
        


        