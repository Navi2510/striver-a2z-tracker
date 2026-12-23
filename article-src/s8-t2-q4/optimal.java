import java.util.*;

class Solution {
    private int xorTill(int n) {
        if (n % 4 == 0) return n;   // 1..n ka XOR: n%4 = 0 → n, 1 → 1, 2 → n+1, 3 → 0
        if (n % 4 == 1) return 1;
        if (n % 4 == 2) return n + 1;
        return 0;
    }

    public int findXOR(int l, int r) {
        return xorTill(r) ^ xorTill(l - 1);   // xor(1..R) ^ xor(1..L-1): 1..L-1 cancel
    }
}
