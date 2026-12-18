class Solution {
public:
    bool isSorted(vector<int>& arr) {
        // comparing neighbours is enough
        for (int i = 1; i < arr.size(); i++) {
            if (arr[i] < arr[i - 1]) {
                return false;             // a drop breaks the order
            }
        }
        return true;
    }
};
