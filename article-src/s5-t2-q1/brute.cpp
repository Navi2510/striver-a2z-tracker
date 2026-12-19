class Solution {
public:
    string frequencySort(string s) {
        unordered_map<char, int> freq;
        for (char c : s) freq[c]++;
        vector<pair<int, char>> v;                    // {count, char}
        for (auto& p : freq) v.push_back({p.second, p.first});
        sort(v.rbegin(), v.rend());                   // most frequent first
        string ans;
        for (auto& p : v) ans += string(p.first, p.second);   // write char count times
        return ans;
    }
};
