import java.util.*;

class Solution {
    public int candy(int[] ratings) {
        int n = ratings.length, sum = 1, i = 1;

        while (i < n) {
            // Step 1: flat → 1 candy, slope reset
            if (ratings[i] == ratings[i - 1]) {
                sum += 1;
                i++;
                continue;
            }

            // Step 2: upar chadhti slope → 2, 3, 4 …
            int peak = 1;
            while (i < n && ratings[i] > ratings[i - 1]) {
                peak++;
                sum += peak;
                i++;
            }

            // Step 3: neeche utarti slope → 1, 2, 3 … (ulta gino)
            int down = 1;
            while (i < n && ratings[i] < ratings[i - 1]) {
                sum += down;
                down++;
                i++;
            }

            // Step 4: down slope peak se lambi → peak ko utna badhana padega
            if (down > peak) sum += down - peak;
        }
        return sum;
    }
}
