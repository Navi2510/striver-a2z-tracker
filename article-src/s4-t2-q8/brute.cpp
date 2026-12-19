class Solution {
    // can we place k cows so every gap is at least dist?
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
        int limit = st.back() - st[0];
        for (int d = 1; d <= limit; d++) {
            if (!canPlace(st, d, k)) return d - 1;    // first failure: previous was the max
        }
        return limit;
    }
};
