class Solution {
public:
    // output {sabse zyada, sabse kam}; tie pe jo pehle aaya
    pair<int, int> highLowFreq(vector<int>& arr) {
        int n = arr.size();
        vector<bool> visited(n, false);

        int maxFreq = 0, minFreq = n + 1, maxEle = 0, minEle = 0;   // Step 1: best/worst count yahan

        // Step 2: har naye element ka count nested loop se
        for (int i = 0; i < n; i++) {
            if (visited[i]) continue;   // pehle gin chuke
            int cnt = 1;
            for (int j = i + 1; j < n; j++) {
                if (arr[j] == arr[i]) {
                    visited[j] = true;   // is copy ko dobara mat gino
                    cnt++;
                }
            }

            if (cnt > maxFreq) {   // Step 3: zyada count → naya max
                maxFreq = cnt;
                maxEle = arr[i];
            }

            if (cnt < minFreq) {   // kam count → naya min
                minFreq = cnt;
                minEle = arr[i];
            }
        }

        return {maxEle, minEle};
    }
};
