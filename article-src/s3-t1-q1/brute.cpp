class Solution {
public:
    int largestElement(vector<int>& arr) {
        sort(arr.begin(), arr.end());   // ascending order
        return arr[arr.size() - 1];     // last element is the largest
    }
};
