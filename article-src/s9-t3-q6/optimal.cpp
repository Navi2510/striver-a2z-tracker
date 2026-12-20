class Solution {
public:
    int sumSubarrayMins(vector<int>& arr) {
        const long long MOD = 1e9 + 7;
        int n = arr.size();
        vector<int> pse(n), nse(n);
        stack<int> st;
        for (int i = 0; i < n; i++) {                      // previous smaller (strict)
            while (!st.empty() && arr[st.top()] >= arr[i]) st.pop();
            pse[i] = st.empty() ? -1 : st.top();
            st.push(i);
        }
        while (!st.empty()) st.pop();
        for (int i = n - 1; i >= 0; i--) {                 // next smaller or EQUAL (avoids double counting)
            while (!st.empty() && arr[st.top()] > arr[i]) st.pop();
            nse[i] = st.empty() ? n : st.top();
            st.push(i);
        }
        long long sum = 0;
        for (int i = 0; i < n; i++) {
            long long left = i - pse[i], right = nse[i] - i;   // subarrays where arr[i] is the minimum
            sum = (sum + left * right % MOD * arr[i]) % MOD;
        }
        return (int)sum;
    }
};
