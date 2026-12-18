class Solution {
public:
    void rotateByOne(vector<int>& arr) {
        int n = arr.size();
        int first = arr[0];               // save it before it is overwritten
        for (int i = 1; i < n; i++) {
            arr[i - 1] = arr[i];          // shift left by one
        }
        arr[n - 1] = first;               // put the saved element at the end
    }
};
