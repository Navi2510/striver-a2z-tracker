class Solution {
public:
    // output: [value, count] pairs, pehli baar aane ke order me
    vector<pair<int, int>> countFreq(vector<int>& arr) {
        int n = arr.size();
        vector<bool> visited(n, false);   // jo already gin liye unko mark karne ke liye
        vector<pair<int, int>> res;

        // Step 1: har element ke liye
        for (int i = 0; i < n; i++) {
            if (visited[i]) continue;   // pehle gin chuke → skip
            int cnt = 1;

            // Step 2: aage ke saare same elements gino
            for (int j = i + 1; j < n; j++) {
                if (arr[j] == arr[i]) {
                    visited[j] = true;   // is copy ko dobara mat gino
                    cnt++;
                }
            }

            res.push_back({arr[i], cnt});   // Step 3: [value, count] save
        }

        return res;
    }
};
