class Solution {
public:
    vector<int> convertMinToMaxHeap(vector<int> arr) {
        sort(arr.rbegin(), arr.rend());   // Step 1: descending sort → hamesha max heap
        return arr;
    }
};
