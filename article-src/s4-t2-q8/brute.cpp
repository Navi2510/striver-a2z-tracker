class Solution {
    bool canPlace(vector<int>& st, int dist, int k) {
        int cows = 1, last = st[0];   // pehli cow pehle stall pe
        for (int i = 1; i < (int)st.size(); i++) {
            if (st[i] - last >= dist) {   // kam se kam dist door → yahan cow
                cows++;
                last = st[i];
            }

            if (cows >= k) return true;   // saari cows lag gayi
        }

        return cows >= k;
    }

public:
    int aggressiveCows(vector<int>& stalls, int k) {
        vector<int> st = stalls;

        sort(st.begin(), st.end());   // Step 1: stalls sort
        int limit = st.back() - st[0];

        for (int d = 1; d <= limit; d++) {           // Step 2: distance 1 se badhao
            if (!canPlace(st, d, k)) return d - 1;   // pehla fail → usse pichhla max
        }

        return limit;
    }
};
