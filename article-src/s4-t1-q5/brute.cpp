class Solution {
public:
    vector<int> getFloorAndCeil(vector<int>& arr, int x) {
        int floor = -1, ceil = -1;
        for (int v : arr) {
            if (v <= x) floor = v;                    // last value <= x (sorted)
            if (v >= x && ceil == -1) ceil = v;       // first value >= x
        }
        return {floor, ceil};
    }
};
