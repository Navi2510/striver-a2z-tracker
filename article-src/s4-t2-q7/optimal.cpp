class Solution {
public:
    int findKthPositive(vector<int>& arr, int k) {
        int low = 0, high = (int) arr.size() - 1;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            int missing = arr[mid] - (mid + 1);       // numbers missing before arr[mid]
            if (missing < k) low = mid + 1;
            else high = mid - 1;
        }
        return low + k;                               // = high + 1 + k
    }
};
