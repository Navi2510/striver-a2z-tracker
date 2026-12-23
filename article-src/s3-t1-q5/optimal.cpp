class Solution {
public:
    void rotateByOne(vector<int>& arr) {
        int n = arr.size();

        int first = arr[0];   // Step 1: pehla save karo, warna overwrite ho jayega
        for (int i = 1; i < n; i++) {
            arr[i - 1] = arr[i];   // Step 2: sab ek step left: [2,3,4,5,5]
        }

        arr[n - 1] = first;   // Step 3: saved 1 end me
    }
};
