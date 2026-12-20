class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashMap = defaultdict(list)
        for s in strs:
            anagram = [0] * 26
            for c in s:
                anagram[ord(c)-ord('a')]+=1
            hashMap[tuple(anagram)].append(s)
        return list(hashMap.values())
