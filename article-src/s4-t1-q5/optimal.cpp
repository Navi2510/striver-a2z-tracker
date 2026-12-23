class Solution {
public:
    vector<int> getFloorAndCeil(vector<int>& arr, int x) {
        int n = arr.size(), floor = -1, ceil = -1;
        int low = 0, high = n - 1;

        // Step 1: floor: sabse badi value ≤ x
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (arr[mid] <= x) {   // chalti hai → save, aur badi right me dhoondo
                floor = arr[mid];
                low = mid + 1;
            } else high = mid - 1;
        }

        low = 0;   // Step 2: ceil ke liye range reset
        high = n - 1;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (arr[mid] >= x) {   // chalti hai → save, aur chhoti left me dhoondo
                ceil = arr[mid];
                high = mid - 1;
            } else low = mid + 1;
        }

        return {floor, ceil};
    }
};
