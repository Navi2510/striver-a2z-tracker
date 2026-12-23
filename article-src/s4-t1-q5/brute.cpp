class Solution {
public:
    vector<int> getFloorAndCeil(vector<int>& arr, int x) {
        int floor = -1, ceil = -1;

        for (int v : arr) {                       // Step 1: ek pass
            if (v <= x) floor = v;                // ≤ x wali last value = floor (sorted)
            if (v >= x && ceil == -1) ceil = v;   // ≥ x wali pehli value = ceil
        }

        return {floor, ceil};
    }
};
