class Solution {
public:
    string removeKdigits(string num, int k) {
        string st;   // digits ka stack

        for (char c : num) {   // Step 1: har digit

            while (k > 0 && !st.empty() && st.back() > c) {   // Step 2: pichhla digit bada → hatao (k bacha ho to)
                st.pop_back();
                k--;
            }

            st.push_back(c);   // digit rakho
        }

        st.resize(st.size() - k);   // Step 3: k bacha → end se kaato
        int i = 0;

        while (i < (int)st.size() && st[i] == '0') i++;   // Step 4: leading zeros hatao
        string ans = st.substr(i);
        return ans.empty() ? "0" : ans;   // khaali → "0"
    }
};
