class Solution {
public:
    vector<int> leaders(vector<int>& arr) {
        vector<int> res;
        int n = arr.size();

        for (int i = 0; i < n; i++) {   // Step 1: har element
            bool leader = true;

            for (int j = i + 1; j < n; j++) {   // Step 2: right me koi bada hai?
                if (arr[j] > arr[i]) {
                    leader = false;
                    break;
                }
            }

            if (leader) res.push_back(arr[i]);   // koi bada nahi → leader
        }

        return res;
    }
};
