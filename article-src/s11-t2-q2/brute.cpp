class Solution {
public:
    int kthSmallest(vector<int> arr, int k) {
        sort(arr.begin(), arr.end());   // Step 1: sort

        return arr[k - 1];   // Step 2: index k-1
    }
};
