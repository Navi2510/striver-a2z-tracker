class Solution {
public:
    int findKRotation(vector<int>& arr) {
        int low = 0, high = (int)arr.size() - 1, ans = INT_MAX, index = -1;

        while (low <= high) {   // Step 1: binary search (min + uska index)
            int mid = low + (high - low) / 2;

            if (arr[low] <= arr[high]) {   // Step 2: poori range sorted → pehla hi minimum → stop
                if (arr[low] < ans) {
                    ans = arr[low];
                    index = low;
                }

                break;
            }

            if (arr[low] <= arr[mid]) {   // Step 3: left half sorted → uska min arr[low] candidate
                if (arr[low] < ans) {
                    ans = arr[low];
                    index = low;
                }

                low = mid + 1;   // left half hatao, right me dhoondo
            } else {             // right half sorted → uska min arr[mid] candidate
                if (arr[mid] < ans) {
                    ans = arr[mid];
                    index = mid;
                }

                high = mid - 1;   // right half hatao
            }
        }

        return index;   // Step 4: rotations = minimum ka index
    }
};
