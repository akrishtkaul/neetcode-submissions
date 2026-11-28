class Solution:
    def trap(self, height: List[int]) -> int:

        l_wall = 0
        r_wall = 0
        n = len(height)
        l_heights = [0] * n
        r_heights = [0] * n

        for i in range(n):
            l_heights[i] = l_wall
            l_wall = max(l_wall, height[i])

            
    
        for j in range(n - 1, -1, -1):
            r_heights[j] = r_wall
            r_wall = max(r_wall, height[j])

  
        
        total = 0
        for k in range(n):
            potential = min(r_heights[k], l_heights[k])

            total += max(0 , potential - height[k])
        
        return total
        