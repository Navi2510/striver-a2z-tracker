class Solution {
public:
    vector<int> replaceWithRank(vector<int> arr) {
        int n = arr.size();
        vector<int> ans(n);
        for (int i = 0; i < n; i++) {
            set<int> smaller;   // Step 1: arr[i] se chhoti distinct values
            for (int x : arr)
                if (x < arr[i]) smaller.insert(x);

            ans[i] = smaller.size() + 1;   // Step 2: rank = distinct chhote + 1
        }
        return ans;
    }
};
