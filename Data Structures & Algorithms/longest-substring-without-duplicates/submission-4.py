class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 0
        hashSet = set()
        maxL = 0
        while r<len(s):
            while r<len(s) and s[r] not in hashSet:
                hashSet.add(s[r])
                r+=1
            
            maxL = max(maxL, r-l)

            while r<len(s) and s[r] in hashSet:
                hashSet.remove(s[l])
                l+=1
        return maxL
            
            


                
            

            

