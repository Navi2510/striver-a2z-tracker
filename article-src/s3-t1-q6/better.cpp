class Solution {
public:
    void leftRotate(vector<int>& arr, int d) {
        int n = arr.size();
        d = d % n;
        vector<int> temp(d);
        for (int i = 0; i < d; i++) {
            temp[i] = arr[i];             // 1. save the first d elements
        }
        for (int i = d; i < n; i++) {
            arr[i - d] = arr[i];          // 2. shift the rest left by d
        }
        for (int i = 0; i < d; i++) {
            arr[n - d + i] = temp[i];     // 3. put the saved ones at the end
        }
    }
};
