class Solution {
public:
    long long contribution(vector<int>& a, bool isMax) {
        int n = a.size();
        vector<int> prev(n), next(n);
        stack<int> st;

        // Step 1: prev bada/chhota ka index
        for (int i = 0; i < n; i++) {
            while (!st.empty() && (isMax ? a[st.top()] <= a[i] : a[st.top()] >= a[i])) st.pop();
            prev[i] = st.empty() ? -1 : st.top();   // left limit
            st.push(i);
        }
        while (!st.empty()) st.pop();

        for (int i = n - 1; i >= 0; i--) {   // Step 2: next bada/chhota (ek side strict → double count nahi)
            while (!st.empty() && (isMax ? a[st.top()] < a[i] : a[st.top()] > a[i])) st.pop();
            next[i] = st.empty() ? n : st.top();   // right limit
            st.push(i);
        }

        long long sum = 0;

        // Step 3: value × (left choices × right choices)
        for (int i = 0; i < n; i++) sum += (long long)(i - prev[i]) * (next[i] - i) * a[i];
        return sum;
    }

    long long subArrayRanges(vector<int>& nums) {
        return contribution(nums, true) - contribution(nums, false);   // Σmax - Σmin
    }
};
