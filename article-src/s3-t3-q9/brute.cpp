class Solution {
public:
    vector<int> findMissingRepeatingNumbers(vector<int>& a) {
        int n = a.size(), repeating = -1, missing = -1;

        for (int x = 1; x <= n; x++) {   // Step 1: 1..n ka har x
            int cnt = 0;
            for (int v : a)
                if (v == x) cnt++;   // x kitni baar aaya

            if (cnt == 2)

                repeating = x;   // Step 2: do baar → repeating
            else if (cnt == 0)
                missing = x;   // zero baar → missing
            if (repeating != -1 && missing != -1) break;
        }

        return {repeating, missing};
    }
};
