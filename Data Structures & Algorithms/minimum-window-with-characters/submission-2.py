class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        if len(t) > len(s): return ""

        if s==t: return t
        
        required, have = {}, {}

        for i in t:
            required[i] = 1 + required.get(i, 0)
        
        l = 0
        output = ""
        outputL = float('inf')
        for r in range(len(s)):
            have[s[r]] = 1 + have.get(s[r], 0)

            if len(have) < len(required): continue

            while l<=r:
                if (s[l] in required and have[s[l]] > required[s[l]]) or (s[l] not in required):
                    have[s[l]]-=1
                    l+=1
                else:
                    break

            # print(have, required)
            flag = True
            for i in required:
                if i not in have or have[i]<required[i]:
                    flag=False
                    break
                
            if flag and r-l+1 <= outputL:
                        outputL = r-l+1
                        output = s[l:r+1]   
                    
        return output
                

