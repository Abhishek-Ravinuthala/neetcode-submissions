class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False
        
        counts1 = {}
        counts2 = {}
        for c in range(len(s1)):
            counts1[s1[c]] = 1 + counts1.get(s1[c], 0)
            counts2[s2[c]] = 1 + counts2.get(s2[c], 0)
        
        l = 0
        for r in range(len(s1), len(s2)):
            if counts1 == counts2:
                return True
            
            counts2[s2[r]] = 1 + counts2.get(s2[r], 0)
            
            counts2[s2[l]]-=1
            
            if counts2[s2[l]] == 0:
                del counts2[s2[l]]
            l+=1
        return counts1==counts2

