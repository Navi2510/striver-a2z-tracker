import java.util.*;

class Solution {
    public double fractionalKnapsack(int[] val, int[] wt, int W) {
        int n = val.length;
        Integer[] idx = new Integer[n];
        for (int i = 0; i < n; i++) idx[i] = i;

        // Step 1: value/weight ratio ke hisaab se bada pehle
        Arrays.sort(idx, (a, b) -> Double.compare((double) val[b] / wt[b], (double) val[a] / wt[a]));
        double total = 0;

        // Step 2: order me bharte jao
        for (int i : idx) {
            if (wt[i] <= W) {   // poora aa gaya
                total += val[i];
                W -= wt[i];
            } else {   // bachi jagah ka hissa lo aur ruk jao
                total += (double) val[i] / wt[i] * W;
                break;
            }
        }
        return total;
    }
}
