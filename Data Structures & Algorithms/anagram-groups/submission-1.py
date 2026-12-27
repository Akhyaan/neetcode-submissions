class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d=dict()
        for i in strs:
            count=[0]*26
            for c in i:
                count[ord(c)-ord("a")]+=1
            if tuple(count) in d:
                d[tuple(count)].append(i)
            else:
                d[tuple(count)]=[i]
        return list(d.values())