class Solution {
public:
    int totalFruit(vector<int>& fruits) {
        unordered_map<int, int> cnt;
        int l = 0, best = 0;

        for (int r = 0; r < (int)fruits.size(); r++) {   // Step 1: fruit add
            cnt[fruits[r]]++;

            if (cnt.size() > 2) {                                  // Step 2: invalid → l sirf ek step
                if (--cnt[fruits[l]] == 0) cnt.erase(fruits[l]);   // count 0 → type hatao
                l++;
            }

            if (cnt.size() <= 2) best = max(best, r - l + 1);   // Step 3: valid ho tabhi best
        }

        return best;
    }
};
