class Solution {
public:
    vector<int> countNGEs(vector<int>& arr, vector<int>& indices) {
        vector<int> ans;

        for (int idx : indices) {   // Step 1: har query
            int cnt = 0;

            for (int j = idx + 1; j < (int)arr.size(); j++)   // Step 2: right me sab
                if (arr[j] > arr[idx]) cnt++;                 // bada → count
            ans.push_back(cnt);
        }

        return ans;
    }
};
