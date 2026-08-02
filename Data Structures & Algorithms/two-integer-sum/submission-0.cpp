class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        unordered_map<int, int> index;
        for(int i=0;i<nums.size();i++){
            index[nums[i]]=i;
        }

        for(int j=0;j<nums.size();j++){
            int dif=target-nums[j];
            if(index.count(dif) && index[dif]!=j){
                return {j,index[dif]};
            }
        }
        return {};
    }
};
