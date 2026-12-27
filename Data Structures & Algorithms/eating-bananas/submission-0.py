class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        output = float('inf')
        while l<=r:
            mid = l + (r-l)//2
            hours = 0
            for i in range(len(piles)):
                hours += math.ceil(piles[i]/mid)
            if hours > h:
                l = mid + 1
            elif hours <= h:
                r = mid - 1
                output = min(output, mid)
        return output


        