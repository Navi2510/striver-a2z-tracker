class Solution {
public:
    int largestElement(vector<int>& arr) {
        sort(arr.begin(), arr.end());   // Step 1: chhote se bade sort

        return arr[arr.size() - 1];   // Step 2: last wala sabse bada
    }
};
