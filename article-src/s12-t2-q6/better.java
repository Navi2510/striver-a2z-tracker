import java.util.*;

class Solution {
    public int candy(int[] ratings) {
        int n = ratings.length;
        int[] left = new int[n];

        // Step 1: left pass same
        left[0] = 1;
        for (int i = 1; i < n; i++) left[i] = ratings[i] > ratings[i - 1] ? left[i - 1] + 1 : 1;

        // Step 2: right pass me array ki jagah ek variable
        int cur = 1, sum = left[n - 1];
        for (int i = n - 2; i >= 0; i--) {
            cur = ratings[i] > ratings[i + 1] ? cur + 1 : 1;
            sum += Math.max(left[i], cur);   // dono rules ka max
        }
        return sum;
    }
}
