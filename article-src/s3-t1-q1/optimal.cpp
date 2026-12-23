class Solution {
public:
    int largestElement(vector<int>& arr) {
        int maxi = arr[0];   // Step 1: pehla element = abhi ka max

        for (int i = 1; i < arr.size(); i++) {   // Step 2: baaki sab dekho
            if (arr[i] > maxi) {                 // bada mila (5 > 2) → max update
                maxi = arr[i];
            }
        }

        return maxi;   // Step 3
    }
};
