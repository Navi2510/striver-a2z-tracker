class Solution {
public:
    int findKRotation(vector<int>& arr) {
        int idx = 0;
        for (int i = 1; i < arr.size(); i++) {
            if (arr[i] < arr[idx]) idx = i;                   // index of the minimum
        }
        return idx;
    }
};
