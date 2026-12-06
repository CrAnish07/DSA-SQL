class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        // ordered_map<int, int> mpp;
        unordered_map<int,int> score;
        
        vector<int> res;
        for(int i = 0; i < nums.size(); i++) {
            score[nums[i]]+=1;
        }
        priority_queue<std::pair<int, int>> pq;

        for(auto pair:score){
            int key=pair.first;
            int value=pair.second;
            cout<<key<<value;
            pq.push({value,key});
        }


        // for(const auto& pair : mpp) {
        //     if(pair.second >= k) {
        //         res.push_back(pair.first);
        //     }
        // }unordered_map<std::string, int> scores
        int i = 1;
        while(i <= k) {
            auto [first, second] = pq.top();
            // cout<<val;
            res.push_back(second);
            pq.pop();
            i++;
        }
        return res;
    }
};