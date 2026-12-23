class Solution {
    long long ans;

    void solve(int i, long long sum) {
        if (i < 1) {     // Step 1: base case: sab add ho gaya
            ans = sum;   // sum ready → answer save
            return;
        }

        solve(i - 1, sum + i);   // Step 2: i ko sum me jodo, i-1 pe jao: (3,0)→(2,3)→(1,5)→(0,6)
    }

public:
    long long sumOfN(int n) {
        solve(n, 0);   // n se shuru, sum 0
        return ans;
    }
};
