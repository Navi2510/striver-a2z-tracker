class Solution {
public:
    int maxDepth(string s) {
        stack<char> st;
        int ans = 0;
        for (char c : s) {
            if (c == '(') {   // Step 1: '(' → push
                st.push(c);
                ans = max(ans, (int)st.size());   // stack size = abhi ki depth
            } else if (c == ')')
                st.pop();   // ')' → pop
        }

        return ans;
    }
};
