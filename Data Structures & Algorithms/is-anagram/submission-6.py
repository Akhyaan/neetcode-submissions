class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ds=dict()
        dt=dict()
        if len(s)!=len(t):
            return False
        for i in range(len(s)):
            if s[i] in ds:
                ds[s[i]]+=1
            else:
                ds[s[i]]=1
        for i in range(len(t)):
            if t[i] in dt:
                dt[t[i]]+=1
            else:
                dt[t[i]]=1
        return ds==dt
        
        