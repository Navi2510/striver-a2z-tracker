class Solution {
public:
    int floorSqrt(long long n) {
        long long ans = 0;

        for (long long i = 1; i * i <= n; i++) {   // Step 1: i*i <= n tak badhao
            ans = i;                               // abhi tak ka valid root
        }

        return (int)ans;
    }
};
