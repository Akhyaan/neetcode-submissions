class Solution:

    def encode(self, strs: List[str]) -> str:
        a=""
        for i in strs:
            a+=str(len(i))+"#"+i
        return a

    def decode(self, s: str) -> List[str]:
        l=[]
        c=''
        i=0
        while i<len(s):
            if s[i].isdigit():
                c+=s[i]
                i+=1
            elif s[i]=="#":
                l.append(int(c))
                i=i+1+int(c)
                c=''
            else:
                i+=1
        res=[]
        count=0
        print(l)
        i=0
        while i < len(s):
            if s[i]=="#":
                res.append(s[i+1:i+1+l[count]])
                i+=1+l[count]
                count+=1
            else:
                i+=1   
        return res
