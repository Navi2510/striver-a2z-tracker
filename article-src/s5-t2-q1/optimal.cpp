class Solution {
public:
    string frequencySort(string s) {
        int freq[128] = {0};
        for (char c : s) freq[(int) c]++;
        vector<vector<char>> bucket(s.size() + 1);    // bucket[f] = chars seen f times
        for (int c = 0; c < 128; c++) if (freq[c] > 0) bucket[freq[c]].push_back((char) c);
        string ans;
        for (int f = s.size(); f >= 1; f--) {         // biggest frequency first
            for (char c : bucket[f]) ans += string(f, c);
        }
        return ans;
    }
};
