class Solution {
public:
    int findPlatform(vector<int>& arr, vector<int>& dep) {
        // Step 1: arrivals aur departures alag alag sort
        sort(arr.begin(), arr.end());
        sort(dep.begin(), dep.end());
        int i = 0, j = 0, cnt = 0, ans = 0;

        // Step 2: time line pe chalo, jo event pehle wo pehle
        while (i < (int)arr.size()) {
            if (arr[i] <= dep[j]) {   // train aayi (same time pe aana pehle)
                cnt++;
                i++;
            } else {   // ek train gayi
                cnt--;
                j++;
            }

            // Step 3: max bheed
            ans = max(ans, cnt);
        }
        return ans;
    }
};
