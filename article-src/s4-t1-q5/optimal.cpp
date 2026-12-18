class Solution {
public:
    vector<int> getFloorAndCeil(vector<int>& arr, int x) {
        int n = arr.size(), floor = -1, ceil = -1;
        int low = 0, high = n - 1;
        while (low <= high) {                         // largest value <= x
            int mid = low + (high - low) / 2;
            if (arr[mid] <= x) { floor = arr[mid]; low = mid + 1; }
            else high = mid - 1;
        }
        low = 0; high = n - 1;
        while (low <= high) {                         // smallest value >= x
            int mid = low + (high - low) / 2;
            if (arr[mid] >= x) { ceil = arr[mid]; high = mid - 1; }
            else low = mid + 1;
        }
        return {floor, ceil};
    }
};
