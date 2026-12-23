class Solution {
public:
    int searchInsert(vector<int>& arr, int x) {
        int low = 0, high = (int)arr.size() - 1;

        int ans = arr.size();   // Step 1: default n (koi index na mile to)

        while (low <= high) {   // Step 2: binary search
            int mid = low + (high - low) / 2;
            if (arr[mid] >= x) {   // mid condition satisfy karta
                ans = mid;         // candidate save, shayad isse pehle bhi ho
                high = mid - 1;    // left me aur dhoondo
            } else {
                low = mid + 1;   // condition nahi → answer right me
            }
        }

        return ans;   // Step 3
    }
};
