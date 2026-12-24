import java.util.*;

class Solution {
    public boolean checkValidString(String s) {
        int min = 0, max = 0;   // open brackets ki possible range

        for (char c : s.toCharArray()) {
            // Step 1: range update
            if (c == '(') {
                min++;
                max++;
            } else if (c == ')') {
                min--;
                max--;
            } else {   // '*' → ')' maano to min−1, '(' maano to max+1
                min--;
                max++;
            }

            // Step 2: max < 0 → kisi bhi tarah close zyada
            if (max < 0) return false;

            // Step 3: min negative nahi ho sakta
            if (min < 0) min = 0;
        }

        // Step 4: 0 open possible hai?
        return min == 0;
    }
}
