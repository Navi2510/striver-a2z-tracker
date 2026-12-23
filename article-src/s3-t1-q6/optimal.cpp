class Solution {
public:
    void leftRotate(vector<int>& arr, int d) {
        int n = arr.size();

        d = d % n;   // Step 1: extra rotations hatao

        reverse(arr.begin(), arr.begin() + d);   // Step 2: pehle d reverse: [3,2,1,...]

        reverse(arr.begin() + d, arr.end());   // Step 3: baaki reverse: [...,7,6,5,4]

        reverse(arr.begin(), arr.end());   // Step 4: poora reverse → [4,5,6,7,1,2,3]
    }
};
