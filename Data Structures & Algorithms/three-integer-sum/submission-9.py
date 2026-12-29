class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res=[]
        for i in range(len(nums)):
            if i>0 and nums[i]==nums[i-1]:
                continue
            l=i+1
            h=len(nums)-1
            while l<h:
                tots=nums[i]+nums[l]+nums[h]
                if tots>0:
                    h-=1
                elif tots<0:
                    l+=1
                else:
                    res.append([nums[i],nums[l],nums[h]])
                    l+=1
                    while l<h and nums[l]==nums[l-1]:
                        l+=1
        return res
                