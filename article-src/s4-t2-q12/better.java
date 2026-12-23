import java.util.*;

class Solution {
    public double minmaxGasDist(int[] stations, int k) {
        int n = stations.length;
        int[] howMany = new int[n - 1];
        // max-heap: {section length, gap index}
        PriorityQueue<double[]> pq = new PriorityQueue<>((a, b) -> Double.compare(b[0], a[0]));

        // Step 1: har gap heap me
        for (int i = 0; i < n - 1; i++) pq.add(new double[] {stations[i + 1] - stations[i], i});

        for (int s = 1; s <= k; s++) {   // Step 2: k baar: sabse lamba section nikalo
            double[] top = pq.poll();
            int i = (int) top[1];
            howMany[i]++;   // us gap me station
            double diff = stations[i + 1] - stations[i];
            pq.add(new double[] {diff / (howMany[i] + 1), i});   // naya section length wapas heap me
        }

        return pq.peek()[0];   // Step 3: top = sabse lamba
    }
}
