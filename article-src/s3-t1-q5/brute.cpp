class Solution {
public:
    void rotateByOne(vector<int>& arr) {
        int n = arr.size();
        vector<int> temp(n);
        for (int i = 1; i < n; i++) {
            temp[i - 1] = arr[i];         // everyone moves one step left
        }
        temp[n - 1] = arr[0];             // first element goes to the end
        for (int i = 0; i < n; i++) {
            arr[i] = temp[i];             // copy back
        }
    }
};
