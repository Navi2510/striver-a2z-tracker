class Solution {
public:
    int totalFruit(vector<int>& fruits) {
        unordered_map<int, int> cnt;                       // type -> count in the window
        int l = 0, best = 0;
        for (int r = 0; r < (int)fruits.size(); r++) {
            cnt[fruits[r]]++;
            while (cnt.size() > 2) {                       // shrink until at most 2 types
                if (--cnt[fruits[l]] == 0) cnt.erase(fruits[l]);
                l++;
            }
            best = max(best, r - l + 1);
        }
        return best;
    }
};
