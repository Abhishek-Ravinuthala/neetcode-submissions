class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = [[] for _ in range(len(nums)+1)]
        hashCount = {}
        for i in nums:
            hashCount[i] = 1+hashCount.get(i, 0)
        for ele, cou in hashCount.items():
            count[cou].append(ele)
        
        output = []
        for i in range(len(nums), -1, -1):
            if len(output) == k:
                    return output
            elements = count[i]
            for i in elements:
                if len(output) == k:
                    return output
                output.append(i)
