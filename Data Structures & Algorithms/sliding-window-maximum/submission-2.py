class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        indexHash = {}
        for i, n in enumerate(nums):
            indexHash[n] = i

        output = []
        window = []
        heapq.heapify(window)
        for r in range(len(nums)):

            while window and indexHash[-window[0]] + k <= r:
                heapq.heappop(window)

            heapq.heappush(window, -nums[r])

            if len(window) >= k:
                output.append(-window[0])

        return output
