class Solution {
public:
    string removeKdigits(string num, int k) {
        string st;                                         // used as a stack of digits
        for (char c : num) {
            while (k > 0 && !st.empty() && st.back() > c) {
                st.pop_back();                             // a bigger digit before a smaller one: remove it
                k--;
            }
            st.push_back(c);
        }
        st.resize(st.size() - k);                          // still need removals: cut from the end
        int i = 0;
        while (i < (int)st.size() && st[i] == '0') i++;    // strip leading zeros
        string ans = st.substr(i);
        return ans.empty() ? "0" : ans;
    }
};
