class Solution {
public:
    int searchInsert(vector<int>& arr, int x) {
        int low = 0, high = (int)arr.size() - 1;
        int ans = arr.size();                         // default when no index qualifies
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (arr[mid] >= x) {
                ans = mid;                            // candidate; look for a smaller one
                high = mid - 1;
            } else {
                low = mid + 1;
            }
        }
        return ans;
    }
};
