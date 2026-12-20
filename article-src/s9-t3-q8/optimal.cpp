class Solution {
public:
    // sum over all subarrays of (min or max), using contribution of each element
    long long contribution(vector<int>& a, bool isMax) {
        int n = a.size();
        vector<int> prev(n), next(n);
        stack<int> st;
        for (int i = 0; i < n; i++) {
            while (!st.empty() && (isMax ? a[st.top()] <= a[i] : a[st.top()] >= a[i])) st.pop();
            prev[i] = st.empty() ? -1 : st.top();
            st.push(i);
        }
        while (!st.empty()) st.pop();
        for (int i = n - 1; i >= 0; i--) {
            while (!st.empty() && (isMax ? a[st.top()] < a[i] : a[st.top()] > a[i])) st.pop();
            next[i] = st.empty() ? n : st.top();
            st.push(i);
        }
        long long sum = 0;
        for (int i = 0; i < n; i++) sum += (long long)(i - prev[i]) * (next[i] - i) * a[i];
        return sum;
    }
    long long subArrayRanges(vector<int>& nums) {
        return contribution(nums, true) - contribution(nums, false);   // sum(max) - sum(min)
    }
};
