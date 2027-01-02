class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        f1={}
        for i in range(len(s1)):
            f1[s1[i]]=f1.get(s1[i],0)+1
        for l in range(len(s2)-len(s1)+1):
            r=l+len(s1)-1
            f2={}
            for i in s2[l:r+1]:
                f2[i]=f2.get(i,0)+1
            if f2==f1:
                return True
        return False
        