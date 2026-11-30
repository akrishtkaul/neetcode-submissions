class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        dq = deque()
        output = []

        for i in range(k):
            while dq and nums[ dq[-1] ] <= nums[i]:
                dq.pop()
            dq.append( i )

        output.append( nums [ dq[0] ] )

        for j in range(k, len(nums)): 
            l = j - k + 1
            if dq[0] < l:
                dq.popleft()
            while dq and nums[ dq[-1] ] <= nums[j]:
                dq.pop()
            dq.append( j )
            output.append(nums [ dq[0] ] )
            
        return output

        