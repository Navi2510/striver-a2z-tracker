class Solution {
public:
    int maxLen(vector<int>& arr) {
        int n = arr.size(), maxi = 0;
        for (int i = 0; i < n; i++) {
            int sum = 0;
            for (int j = i; j < n; j++) {
                sum += arr[j];                            // sum of arr[i..j]
                if (sum == 0) maxi = max(maxi, j - i + 1);
            }
        }
        return maxi;
    }
};
