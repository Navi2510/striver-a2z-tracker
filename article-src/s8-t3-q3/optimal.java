import java.util.*;

class Solution {
    public int countPrimes(int n) {
        if (n < 3) return 0;                    // 2 se chhote koi prime nahi
        boolean[] composite = new boolean[n];   // false = abhi prime ho sakta

        for (int i = 2; (long) i * i < n; i++) {   // Step 1: √n tak
            if (!composite[i]) {                   // i prime hai

                // Step 2: i*i se multiples kaato
                for (int j = i * i; j < n; j += i) composite[j] = true;
            }
        }

        int cnt = 0;

        for (int i = 2; i < n; i++)

            if (!composite[i]) cnt++;   // Step 3: jo bache wo prime
        return cnt;
    }
}
