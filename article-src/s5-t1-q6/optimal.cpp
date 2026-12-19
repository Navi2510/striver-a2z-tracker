class Solution {
public:
    bool rotateString(string s, string goal) {
        // every rotation of s is a substring of s + s
        return s.size() == goal.size() && (s + s).find(goal) != string::npos;
    }
};
