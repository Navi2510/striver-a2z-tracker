class Solution {
public:
    void leftRotate(vector<int>& arr, int d) {
        int n = arr.size();
        d = d % n;
        reverse(arr.begin(), arr.begin() + d);   // 1. reverse first d
        reverse(arr.begin() + d, arr.end());     // 2. reverse the rest
        reverse(arr.begin(), arr.end());         // 3. reverse the whole array
    }
};
