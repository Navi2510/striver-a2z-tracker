class Solution {
    bool canPlace(vector<int>& st, int dist, int k) {
        int cows = 1, last = st[0];
        for (int i = 1; i < (int) st.size(); i++) {
            if (st[i] - last >= dist) { cows++; last = st[i]; }
            if (cows >= k) return true;
        }
        return cows >= k;
    }
public:
    int aggressiveCows(vector<int>& stalls, int k) {
        vector<int> st = stalls;
        sort(st.begin(), st.end());
        int low = 1, high = st.back() - st[0];
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (canPlace(st, mid, k)) low = mid + 1;  // works: try a bigger distance
            else high = mid - 1;
        }
        return high;                                  // last distance that worked
    }
};
