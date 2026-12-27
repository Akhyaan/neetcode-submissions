class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d=defaultdict(list)
        for i in strs:
            s=str(sorted(i))
            d[s].append(i)
        l=list()
        for i in d:
            l.append(d[i])
        return l