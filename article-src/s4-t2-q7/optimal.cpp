class Solution {
public:
    int findKthPositive(vector<int>& arr, int k) {
        int low = 0, high = (int)arr.size() - 1;

        while (low <= high) {   // Step 1: binary search
            int mid = low + (high - low) / 2;
            int missing = arr[mid] - (mid + 1);   // arr[mid] se pehle kitne gayab
            if (missing < k)
                low = mid + 1;   // kam gayab → answer aage
            else
                high = mid - 1;   // zyada/equal → peeche
        }

        return low + k;   // Step 2: arr[high] + (k - missing) = low + k
    }
};
