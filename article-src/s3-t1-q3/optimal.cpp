class Solution {
public:
    bool isSorted(vector<int>& arr) {
        for (int i = 1; i < arr.size(); i++) {   // Step 1: sirf neighbours compare
            if (arr[i] < arr[i - 1]) {           // drop mila (3 → 2) → false
                return false;
            }
        }

        return true;   // Step 2: koi drop nahi → sorted
    }
};
