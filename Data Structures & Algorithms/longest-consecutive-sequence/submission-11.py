class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen=set()
        for i in nums:
            if i not in seen:
                seen.add(i)
        c=0
        for i in seen:
            if i-1 not in seen:
                j=1
                x=i+1
                while x in seen:
                    x+=1
                    j+=1
                if j>c:
                    c=j
        return c
