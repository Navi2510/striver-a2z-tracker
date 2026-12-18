class Solution {
    public int subarraysWithXorK(int[] a, int k) {
        int n = a.length, cnt = 0;
        for (int i = 0; i < n; i++) {
            int xr = 0;
            for (int j = i; j < n; j++) {
                xr ^= a[j];                               // xor of a[i..j]
                if (xr == k) cnt++;
            }
        }
        return cnt;
    }
}
