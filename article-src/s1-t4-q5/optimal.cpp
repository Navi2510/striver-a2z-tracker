class Solution {
public:
    bool isArmstrong(int n) {
        int k = to_string(n).size();   // Step 1: digits gino: 153 → 3
        int sum = 0, dup = n;          // dup pe kaam, n compare ke liye bacha rahe

        // Step 2: har digit pe
        while (dup > 0) {
            int d = dup % 10;   // last digit: 153 → 3
            int p = 1;
            for (int t = 0; t < k; t++) p *= d;
            sum += p;         // digit^k jodo: 27, 125, 1
            dup = dup / 10;   // last digit hatao
        }

        return sum == n;   // Step 3: 153 == 153?
    }
};
