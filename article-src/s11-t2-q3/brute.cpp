class Solution {
public:
    vector<int> sortKSorted(vector<int> arr, int k) {
        sort(arr.begin(), arr.end());   // k ka fayda nahi uthaya, seedha sort
        return arr;
    }
};
