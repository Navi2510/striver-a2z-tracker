import java.util.HashMap;

class Solution {
    public int subarraysWithXorK(int[] a, int k) {
        HashMap<Integer, Integer> freq = new HashMap<>(); // prefix xor -> count
        freq.put(0, 1);                                   // empty prefix
        int xr = 0, cnt = 0;
        for (int x : a) {
            xr ^= x;                                      // prefix xor up to here
            int need = xr ^ k;                            // earlier prefix that makes xor k
            cnt += freq.getOrDefault(need, 0);
            freq.put(xr, freq.getOrDefault(xr, 0) + 1);
        }
        return cnt;
    }
}
