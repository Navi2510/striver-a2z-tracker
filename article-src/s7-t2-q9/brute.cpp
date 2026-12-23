class Solution {
public:
    vector<int> subsetSums(vector<int>& arr) {
        int n = arr.size();
        vector<int> ans;

        for (int mask = 0; mask < (1 << n); mask++) {   // Step 1: har mask = ek subset
            int sum = 0;
            for (int i = 0; i < n; i++)
                if (mask >> i & 1) sum += arr[i];
            ans.push_back(sum);   // uska sum
        }

        sort(ans.begin(), ans.end());   // Step 2: sort
        return ans;
    }
};
