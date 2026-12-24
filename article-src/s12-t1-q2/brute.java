import java.util.*;

class Solution {
    public double fractionalKnapsack(int[] val, int[] wt, int W) {
        int n = val.length;
        boolean[] used = new boolean[n];
        double total = 0;

        // Step 1: jab tak jagah hai, sabse best ratio wala bacha item dhoondo
        while (W > 0) {
            int best = -1;
            for (int i = 0; i < n; i++) {
                if (!used[i] && (best == -1 || (double) val[i] / wt[i] > (double) val[best] / wt[best])) best = i;
            }
            if (best == -1) break;   // items khatam
            used[best] = true;

            // Step 2: poora fit ho to poora, warna jitna fit ho utna hissa
            if (wt[best] <= W) {
                total += val[best];
                W -= wt[best];
            } else {
                total += (double) val[best] / wt[best] * W;   // fraction
                W = 0;
            }
        }
        return total;
    }
}
