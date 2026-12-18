class Solution {
public:
    // returns {highest-frequency element, lowest-frequency element}
    // ties: the element that appears first in the array wins
    pair<int, int> highLowFreq(vector<int>& arr) {
        int n = arr.size();
        vector<bool> visited(n, false);
        int maxFreq = 0, minFreq = n + 1, maxEle = 0, minEle = 0;
        for (int i = 0; i < n; i++) {
            if (visited[i]) continue;
            int cnt = 1;
            for (int j = i + 1; j < n; j++) {
                if (arr[j] == arr[i]) {
                    visited[j] = true;
                    cnt++;
                }
            }
            if (cnt > maxFreq) { maxFreq = cnt; maxEle = arr[i]; }
            if (cnt < minFreq) { minFreq = cnt; minEle = arr[i]; }
        }
        return {maxEle, minEle};
    }
};
