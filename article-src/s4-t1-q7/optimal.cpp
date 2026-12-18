class Solution {
    int find(vector<int>& arr, int x, bool first) {
        int low = 0, high = (int)arr.size() - 1, ans = -1;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (arr[mid] == x) {
                ans = mid;
                if (first) high = mid - 1; else low = mid + 1;
            } else if (arr[mid] < x) low = mid + 1;
            else high = mid - 1;
        }
        return ans;
    }
public:
    int count(vector<int>& arr, int x) {
        int first = find(arr, x, true);
        if (first == -1) return 0;
        return find(arr, x, false) - first + 1;       // last - first + 1
    }
};
