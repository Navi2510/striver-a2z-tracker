class Solution {
public:
    int largestElement(vector<int>& arr) {
        int maxi = arr[0];                // first element = current max
        for (int i = 1; i < arr.size(); i++) {
            if (arr[i] > maxi) {          // found something bigger
                maxi = arr[i];
            }
        }
        return maxi;
    }
};
