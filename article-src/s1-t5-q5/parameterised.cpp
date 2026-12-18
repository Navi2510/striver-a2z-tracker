class Solution {
    long long ans;

    void solve(int i, long long sum) {
        if (i < 1) {                      // base case: sum is complete
            ans = sum;
            return;
        }
        solve(i - 1, sum + i);            // carry the running sum down
    }
public:
    long long sumOfN(int n) {
        solve(n, 0);
        return ans;
    }
};
