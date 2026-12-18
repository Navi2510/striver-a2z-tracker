class Solution {
public:
    void leftRotate(vector<int>& arr, int d) {
        int n = arr.size();
        d = d % n;                        // rotating n times = no change
        for (int r = 0; r < d; r++) {     // rotate by one place, d times
            int first = arr[0];
            for (int i = 1; i < n; i++) {
                arr[i - 1] = arr[i];
            }
            arr[n - 1] = first;
        }
    }
};
