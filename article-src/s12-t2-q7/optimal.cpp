class Solution {
public:
    int solve(vector<int>& bt) {
        // Step 1: chhote jobs pehle
        vector<int> a = bt;
        sort(a.begin(), a.end());
        long long time = 0, wait = 0;

        // Step 2: har job ka wait = usse pehle chale jobs ka total
        for (int x : a) {
            wait += time;
            time += x;
        }

        // Step 3: average (floor)
        return wait / a.size();
    }
};
