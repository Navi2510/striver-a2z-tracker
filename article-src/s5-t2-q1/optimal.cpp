class Solution {
public:
    string frequencySort(string s) {
        int freq[128] = {0};

        for (char c : s) freq[(int)c]++;             // Step 1: har char gino
        vector<vector<char>> bucket(s.size() + 1);   // bucket[f] = jo chars f baar aaye

        // Step 2: char ko uske count wale bucket me
        for (int c = 0; c < 128; c++)
            if (freq[c] > 0) bucket[freq[c]].push_back((char)c);
        string ans;

        for (int f = s.size(); f >= 1; f--) {               // Step 3: bada count pehle
            for (char c : bucket[f]) ans += string(f, c);   // char ko f baar likho
        }

        return ans;
    }
};
