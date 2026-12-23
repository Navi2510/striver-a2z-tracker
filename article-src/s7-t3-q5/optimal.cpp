class Solution {
public:
    bool canBreak(int start, const string& s, unordered_set<string>& dict, vector<int>& memo) {
        if (start == (int)s.size()) return true;   // base case

        if (memo[start] != -1) return memo[start];   // Step 1: ye suffix pehle solve → wahi answer

        for (int end = start + 1; end <= (int)s.size(); end++) {   // Step 2: har pehla word
            if (dict.count(s.substr(start, end - start)) && canBreak(end, s, dict, memo)) return memo[start] = 1;
        }

        return memo[start] = 0;   // Step 3: koi tareeka nahi → false yaad rakho
    }

    bool wordBreak(string s, vector<string>& wordDict) {
        unordered_set<string> dict(wordDict.begin(), wordDict.end());
        vector<int> memo(s.size(), -1);
        return canBreak(0, s, dict, memo);
    }
};
