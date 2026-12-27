class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d=dict()
        for i in strs:
            s=str(sorted(i))
            if s in d:
                d[s].append(i)
            else:
                d[s]=[i]
        l=list()
        for i in d:
            l.append(d[i])
        return l