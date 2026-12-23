class Solution {
public:
    string frequencySort(string s) {
        unordered_map<char, int> freq;

        for (char c : s) freq[c]++;   // Step 1: har char gino
        vector<pair<int, char>> v;
        for (auto& p : freq) v.push_back({p.second, p.first});

        sort(v.rbegin(), v.rend());   // Step 2: zyada count wala pehle
        string ans;

        for (auto& p : v) ans += string(p.first, p.second);   // Step 3: har char ko count baar likho
        return ans;
    }
};
