class Solution {
    public boolean isArmstrong(int n) {
        int k = String.valueOf(n).length();   // Step 1: digits gino: 153 → 3
        int sum = 0, dup = n;                 // dup pe kaam, n compare ke liye bacha rahe

        // Step 2: har digit pe
        while (dup > 0) {
            int d = dup % 10;              // last digit: 153 → 3
            sum += (int) Math.pow(d, k);   // digit^k jodo: 27, 125, 1
            dup = dup / 10;                // last digit hatao
        }

        return sum == n;   // Step 3: 153 == 153?
    }
}
