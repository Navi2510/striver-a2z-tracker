class Solution {
public:
    bool rotateString(string s, string goal) {
        if (s.size() != goal.size()) return false;
        int n = s.size();
        for (int k = 0; k < n; k++) {
            string rotated = s.substr(k) + s.substr(0, k);   // move first k chars to the end
            if (rotated == goal) return true;
        }
        return n == 0;
    }
};
