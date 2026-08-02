class Solution {
public:
    bool isAnagram(string s, string t) {
      unordered_map<char, int> freqs;
      unordered_map<char, int> freqt;

      for(char c:s){
        freqs[c]++;
      }
      for(char d:t){
        freqt[d]++;
      }

      if(freqs.size()==freqt.size()){
        for(auto pair:freqs){
            if(freqt[pair.first]!=pair.second){
                return false;
            }
        }
        return true;
      }
      else{
        return false;
      }
    }
};
