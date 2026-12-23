class Solution {
public:
    bool isSorted(vector<int>& arr) {
        int n = arr.size();

        for (int i = 0; i < n; i++) {   // Step 1: har element i

            for (int j = i + 1; j < n; j++) {   // Step 2: uske baad wale har j se compare
                if (arr[j] < arr[i]) {          // baad wala chhota → sorted nahi
                    return false;
                }
            }
        }

        return true;   // Step 3: koi galat pair nahi
    }
};
