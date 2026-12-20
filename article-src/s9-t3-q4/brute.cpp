class Solution {
public:
    vector<int> countNGEs(vector<int>& arr, vector<int>& indices) {
        vector<int> ans;
        for (int idx : indices) {
            int cnt = 0;
            for (int j = idx + 1; j < (int)arr.size(); j++)
                if (arr[j] > arr[idx]) cnt++;              // every greater element to the right
            ans.push_back(cnt);
        }
        return ans;
    }
};
