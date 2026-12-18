class Solution {
    private long ans;

    private void solve(int i, long sum) {
        if (i < 1) {                      // base case: sum is complete
            ans = sum;
            return;
        }
        solve(i - 1, sum + i);            // carry the running sum down
    }

    public long sumOfN(int n) {
        solve(n, 0);
        return ans;
    }
}
