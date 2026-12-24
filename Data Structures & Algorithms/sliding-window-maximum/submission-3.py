class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        window = deque()
        output = []
        for r in range(len(nums)):
            
            while window and window[0] + k <= r:
                window.popleft()

            while window and nums[window[-1]] <= nums[r]:
                window.pop()

            window.append(r)
            if r+1>=k:
                output.append(nums[window[0]])
        return output