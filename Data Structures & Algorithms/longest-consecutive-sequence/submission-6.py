class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashSet = set(nums)
        maxL = 0

        for i in hashSet:
            if i-1 not in hashSet:
                length = 0
                while i+length in hashSet:
                    length+=1
                maxL = max(maxL, length)
        return maxL
