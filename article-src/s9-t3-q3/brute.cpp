class Solution {
public:
    vector<int> nextSmallerElement(vector<int>& arr) {
        int n = arr.size();
        vector<int> ans(n, -1);
        for (int i = 0; i < n; i++)

            for (int j = i + 1; j < n; j++)   // Step 1: right me scan
                if (arr[j] < arr[i]) {        // pehla chhota
                    ans[i] = arr[j];
                    break;
                }
        return ans;
    }
};
