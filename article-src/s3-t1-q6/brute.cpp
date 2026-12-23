class Solution {
public:
    void leftRotate(vector<int>& arr, int d) {
        int n = arr.size();

        d = d % n;   // Step 1: d = 10, n = 7 → 3 hi

        for (int r = 0; r < d; r++) {   // Step 2: d baar ek-ek rotate
            int first = arr[0];         // pehla save
            for (int i = 1; i < n; i++) {
                arr[i - 1] = arr[i];
            }

            arr[n - 1] = first;   // end me
        }
    }
};
