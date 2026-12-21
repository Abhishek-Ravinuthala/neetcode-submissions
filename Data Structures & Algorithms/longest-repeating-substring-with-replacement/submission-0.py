class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        hashMap = {}
        res = 0
        for r in range(len(s)):
            hashMap[s[r]] = 1 + hashMap.get(s[r], 0)

            while (r-l+1) - max(hashMap.values()) > k:
                hashMap[s[l]]-=1
                l+=1
            res = max(res, r-l+1)
        return res
