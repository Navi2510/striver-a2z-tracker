import java.util.HashMap;

class Solution {
    public int subarraysWithXorK(int[] a, int k) {
        HashMap<Integer, Integer> freq = new HashMap<>();

        freq.put(0, 1);   // Step 1: empty prefix (XOR 0)
        int xr = 0, cnt = 0;
        for (int x : a) {
            xr ^= x;                             // Step 2: yahan tak prefix XOR
            int need = xr ^ k;                   // pehle ka prefix jo chahiye: xr ^ k
            cnt += freq.getOrDefault(need, 0);   // utne pieces ka XOR k

            freq.put(xr, freq.getOrDefault(xr, 0) + 1);   // Step 3: apna prefix count
        }

        return cnt;
    }
}
