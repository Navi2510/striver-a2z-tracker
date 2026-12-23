class Solution {
public:
    void rotateByOne(vector<int>& arr) {
        int n = arr.size();
        vector<int> temp(n);

        for (int i = 1; i < n; i++) {   // Step 1: temp me sab ek step left
            temp[i - 1] = arr[i];
        }

        temp[n - 1] = arr[0];   // Step 2: pehla element end me
        for (int i = 0; i < n; i++) {
            arr[i] = temp[i];   // Step 3: wapas copy
        }
    }
};
