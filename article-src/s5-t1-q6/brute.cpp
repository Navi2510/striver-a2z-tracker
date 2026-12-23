class Solution {
public:
    bool rotateString(string s, string goal) {
        if (s.size() != goal.size()) return false;   // Step 1: length alag → kabhi nahi
        int n = s.size();

        for (int k = 0; k < n; k++) {                        // Step 2: har rotation k
            string rotated = s.substr(k) + s.substr(0, k);   // pehle k chars end me: abcde → cdeab (k=2)
            if (rotated == goal) return true;                //  goal mila → true
        }

        return n == 0;
    }
};
