class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for s in strs:
            encoded += str(len(s)) + '_' + s
        return encoded

    def decode(self, s: str) -> List[str]:
        output = []
        i = 0
        while i<len(s):
            start = i
            while s[i]!='_':
                i+=1
            length = int(s[start:i])
            output.append(s[i+1:i+1+length])

            i = i+1+length
        return output




