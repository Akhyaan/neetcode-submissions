class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d=dict()
        freq=[[] for i in range(len(nums)+1)]
        for i in nums:
            d[i]=1 + d.get(i,0)
        for num,f in d.items():
            freq[f].append(num)
        result=[]
        for i in range(len(freq)-1,0,-1):
            for num in freq[i]:
                result.append(num)
                if len(result)==k:
                    return result
        return []
        

        