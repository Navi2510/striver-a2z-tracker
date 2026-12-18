class Solution {
public:
    int searchInsert(vector<int>& arr, int x) {
        for (int i = 0; i < arr.size(); i++) {
            if (arr[i] >= x) return i;                         // first index that satisfies
        }
        return arr.size();                            // none: answer is n
    }
};
