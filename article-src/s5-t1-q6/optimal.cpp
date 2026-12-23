class Solution {
public:
    bool rotateString(string s, string goal) {
        // s+s me har rotation hai: "abcdeabcde" me "cdeab"
        return s.size() == goal.size() && (s + s).find(goal) != string::npos;
    }
};
