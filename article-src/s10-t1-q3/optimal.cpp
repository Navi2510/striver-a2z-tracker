class Solution {
public:
    int totalFruit(vector<int>& fruits) {
        unordered_map<int, int> cnt;
        int l = 0, best = 0;
        for (int r = 0; r < (int)fruits.size(); r++) {
            cnt[fruits[r]]++;
            if (cnt.size() > 2) {                          // slide by one instead of shrinking
                if (--cnt[fruits[l]] == 0) cnt.erase(fruits[l]);
                l++;
            }
            if (cnt.size() <= 2) best = max(best, r - l + 1);
        }
        return best;
    }
};
