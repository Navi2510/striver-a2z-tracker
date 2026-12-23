class Solution {
public:
    int sumSubarrayMins(vector<int>& arr) {
        const long long MOD = 1e9 + 7;
        int n = arr.size();
        vector<int> pse(n), nse(n);
        stack<int> st;

        // Step 1: previous smaller (strict) ka index
        for (int i = 0; i < n; i++) {
            while (!st.empty() && arr[st.top()] >= arr[i]) st.pop();
            pse[i] = st.empty() ? -1 : st.top();   // left me pehla chhota (nahi to -1)
            st.push(i);
        }
        while (!st.empty()) st.pop();

        for (int i = n - 1; i >= 0; i--) {   // Step 2: next smaller-or-equal (double count se bacho)
            while (!st.empty() && arr[st.top()] > arr[i]) st.pop();
            nse[i] = st.empty() ? n : st.top();   // right me pehla chhota/equal (nahi to n)
            st.push(i);
        }

        long long sum = 0;
        for (int i = 0; i < n; i++) {
            long long left = i - pse[i], right = nse[i] - i;   // Step 3: left choices × right choices = kitne subarrays me arr[i] min
            sum = (sum + left * right % MOD * arr[i]) % MOD;   // value × count jodo
        }

        return (int)sum;
    }
};
