class Solution {
public:
    vector<int> leaders(vector<int>& arr) {
        vector<int> res;
        int n = arr.size();
        for (int i = 0; i < n; i++) {
            bool leader = true;
            for (int j = i + 1; j < n; j++) {
                if (arr[j] > arr[i]) {                         // someone on the right is bigger
                    leader = false;
                    break;
                }
            }
            if (leader) res.push_back(arr[i]);
        }
        return res;
    }
};
