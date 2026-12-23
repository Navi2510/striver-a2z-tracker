class Solution {
public:
    bool canBreak(int start, const string& s, unordered_set<string>& dict) {
        if (start == (int)s.size()) return true;   // base case: poori string tooti

        for (int end = start + 1; end <= (int)s.size(); end++) {   // Step 1: har pehla word s[start..end)

            // Step 2: dict me hai aur baaki bhi tootti → true
            if (dict.count(s.substr(start, end - start)) && canBreak(end, s, dict)) return true;
        }

        return false;
    }

    bool wordBreak(string s, vector<string>& wordDict) {
        unordered_set<string> dict(wordDict.begin(), wordDict.end());
        return canBreak(0, s, dict);
    }
};
