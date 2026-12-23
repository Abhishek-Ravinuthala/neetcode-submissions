class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        if len(t) > len(s): return ""

        
        required, window = {}, {}

        for i in t:
            required[i] = 1 + required.get(i, 0)
        
        l = 0
        output = ""
        outputL = float('inf')
        have, need = 0, len(required)
        for r in range(len(s)):
            window[s[r]] = 1 + window.get(s[r], 0)

            if s[r] in required and window[s[r]]==required[s[r]]:
                have+=1
            
            while have==need:
                if (r-l+1) < outputL:
                    output = s[l:r+1]
                    outputL = r-l+1
                
                window[s[l]]-=1
                if s[l] in required and required[s[l]] > window[s[l]]:
                    have-=1
                l+=1
        return output
            