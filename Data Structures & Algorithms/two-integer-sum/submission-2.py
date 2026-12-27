class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hmap=dict()
        for i in range(len(nums)):
            hmap[nums[i]]=i
        for i in range(len(nums)):
            x=target-nums[i]
            if x in hmap and hmap.get(x)!=i:
                return [i,hmap.get(x)]
                
