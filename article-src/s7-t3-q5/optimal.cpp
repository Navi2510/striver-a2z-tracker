class Solution {
public:
    bool canBreak(int start, const string& s, unordered_set<string>& dict, vector<int>& memo) {
        if (start == (int)s.size()) return true;
        if (memo[start] != -1) return memo[start];             // already solved this suffix
        for (int end = start + 1; end <= (int)s.size(); end++) {
            if (dict.count(s.substr(start, end - start)) && canBreak(end, s, dict, memo)) return memo[start] = 1;
        }
        return memo[start] = 0;
    }
    bool wordBreak(string s, vector<string>& wordDict) {
        unordered_set<string> dict(wordDict.begin(), wordDict.end());
        vector<int> memo(s.size(), -1);                        // -1 = not solved yet
        return canBreak(0, s, dict, memo);
    }
};
