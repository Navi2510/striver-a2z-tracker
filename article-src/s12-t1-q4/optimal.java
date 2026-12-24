import java.util.*;

class Solution {
    public boolean lemonadeChange(int[] bills) {
        int five = 0, ten = 0;   // 20 kabhi change me nahi jaata

        for (int b : bills) {
            // Step 1: 5 aaya → bas rakh lo
            if (b == 5) {
                five++;
            }

            // Step 2: 10 aaya → ek 5 wapas
            else if (b == 10) {
                if (five == 0) return false;
                five--;
                ten++;
            }

            // Step 3: 20 aaya → pehle 10 + 5, warna 5 + 5 + 5
            else {
                if (ten > 0 && five > 0) {
                    ten--;
                    five--;
                } else if (five >= 3) {
                    five -= 3;
                } else {
                    return false;
                }
            }
        }
        return true;
    }
}
