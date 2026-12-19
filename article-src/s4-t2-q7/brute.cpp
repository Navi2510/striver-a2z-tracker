class Solution {
public:
    int findKthPositive(vector<int>& arr, int k) {
        for (int v : arr) {
            if (v <= k) k++;                          // v is present, so the answer shifts by one
            else break;
        }
        return k;
    }
};
