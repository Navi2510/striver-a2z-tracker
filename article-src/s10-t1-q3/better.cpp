class Solution {
public:
    int totalFruit(vector<int>& fruits) {
        unordered_map<int, int> cnt;   // type → window me count
        int l = 0, best = 0;

        for (int r = 0; r < (int)fruits.size(); r++) {   // Step 1: fruit add
            cnt[fruits[r]]++;

            while (cnt.size() > 2) {                               // Step 2: 2 se zyada types → left se hatao
                if (--cnt[fruits[l]] == 0) cnt.erase(fruits[l]);   // count 0 → type gayab
                l++;
            }

            best = max(best, r - l + 1);   // Step 3: best update
        }

        return best;
    }
};
