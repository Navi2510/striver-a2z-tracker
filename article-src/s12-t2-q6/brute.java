import java.util.*;

class Solution {
    public int candy(int[] ratings) {
        int n = ratings.length;
        int[] left = new int[n], right = new int[n];

        // Step 1: left se → left neighbour se bada to ek zyada
        left[0] = 1;
        for (int i = 1; i < n; i++) left[i] = ratings[i] > ratings[i - 1] ? left[i - 1] + 1 : 1;

        // Step 2: right se → right neighbour se bada to ek zyada
        right[n - 1] = 1;
        for (int i = n - 2; i >= 0; i--) right[i] = ratings[i] > ratings[i + 1] ? right[i + 1] + 1 : 1;

        // Step 3: dono rules ek saath → max lo
        int sum = 0;
        for (int i = 0; i < n; i++) sum += Math.max(left[i], right[i]);
        return sum;
    }
}
